#!/usr/bin/env python3
"""
详情页设计 Skill — Lovart API 生图脚本
基于 lovart-skill 的 agent_skill.py，封装为详情页批量生图工具。

用法：
    python3 generate.py create-project
    python3 generate.py generate --project-id PID --prompt "..." --output out/01.png
    python3 generate.py batch --project-id PID --prompts-file prompts.json --output-dir out/

环境变量：
    LOVART_ACCESS_KEY   Lovart Access Key
    LOVART_SECRET_KEY   Lovart Secret Key
    LOVART_INSECURE_SSL  设为 1 跳过 SSL 验证
"""

import json
import os
import sys
import urllib.error
import urllib.request
import ssl

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# Try multiple locations for agent_skill.py
CANDIDATE_DIRS = [
    os.path.join(SCRIPT_DIR, "..", "lovart-skill"),
    os.path.join(os.getcwd(), "lovart-skill", "skills", "lovart-skill"),
    os.path.expanduser("~/详情页设计自动化/lovart-skill/skills/lovart-skill"),
    os.path.expanduser("~/.openclaw/workspace/skills/lovart-skill"),
]

LOVART_SKILL_DIR = None
for d in CANDIDATE_DIRS:
    if os.path.exists(os.path.join(d, "agent_skill.py")):
        LOVART_SKILL_DIR = d
        break

if LOVART_SKILL_DIR is None:
    print("Error: Cannot find agent_skill.py. Install lovart-skill first:", file=sys.stderr)
    print("  git clone https://github.com/lovartai/lovart-skill.git", file=sys.stderr)
    sys.exit(1)

sys.path.insert(0, LOVART_SKILL_DIR)
from agent_skill import AgentSkill

BASE_URL = "https://lgw.lovart.ai"
TIMEOUT = 300

# ── 下载 ───────────────────────────────────────────────────────────
_ssl_ctx = ssl.create_default_context()
if os.environ.get("LOVART_INSECURE_SSL") == "1":
    _ssl_ctx.check_hostname = False
    _ssl_ctx.verify_mode = ssl.CERT_NONE

def download_file(url: str, local_path: str) -> str:
    req = urllib.request.Request(url, headers={
        "User-Agent": "Mozilla/5.0",
        "Referer": "https://www.lovart.ai/",
    })
    with urllib.request.urlopen(req, timeout=60, context=_ssl_ctx) as resp:
        data = resp.read()
    os.makedirs(os.path.dirname(local_path) or ".", exist_ok=True)
    with open(local_path, "wb") as f:
        f.write(data)
    return local_path

# ── 生成单屏 ───────────────────────────────────────────────────────
def generate_screen(client: AgentSkill, prompt: str, project_id: str,
                    output_path: str, mode: str = "thinking",
                    model: str = "generate_image_gpt_image_2_high") -> dict:
    """生成一屏详情页图片。"""
    result = client.chat(
        prompt=prompt,
        project_id=project_id,
        mode=mode,
        prefer_models={"IMAGE": [model]}
    )

    status = result.get("final_status", result.get("status", "unknown"))
    image_url = None

    for item in result.get("items", []):
        if item.get("type") == "generator":
            for art in item.get("artifacts", []):
                if art.get("type") == "image":
                    image_url = art["content"]
                    break

    if image_url:
        local = download_file(image_url, output_path)
        return {
            "success": True,
            "image_url": image_url,
            "local_path": local,
            "thread_id": result.get("thread_id", "")
        }

    return {"success": False, "status": status}

# ── CLI ────────────────────────────────────────────────────────────
def main():
    import argparse
    parser = argparse.ArgumentParser(description="详情页设计 Lovart 生图脚本")
    parser.add_argument("--ak", default=os.environ.get("LOVART_ACCESS_KEY"))
    parser.add_argument("--sk", default=os.environ.get("LOVART_SECRET_KEY"))
    parser.add_argument("--base-url", default=BASE_URL)
    parser.add_argument("--timeout", type=int, default=TIMEOUT)
    sub = parser.add_subparsers(dest="cmd")

    sub.add_parser("create-project")

    p = sub.add_parser("generate")
    p.add_argument("--prompt", required=True)
    p.add_argument("--output", required=True)
    p.add_argument("--project-id", required=True)
    p.add_argument("--mode", choices=["thinking", "fast"], default="thinking")
    p.add_argument("--model", default="generate_image_gpt_image_2_high")

    p = sub.add_parser("batch")
    p.add_argument("--prompts-file", required=True)
    p.add_argument("--output-dir", required=True)
    p.add_argument("--project-id", required=True)
    p.add_argument("--mode", choices=["thinking", "fast"], default="thinking")
    p.add_argument("--model", default="generate_image_gpt_image_2_high")

    args = parser.parse_args()

    if not args.ak or not args.sk:
        print("Error: Set LOVART_ACCESS_KEY and LOVART_SECRET_KEY", file=sys.stderr)
        sys.exit(1)

    client = AgentSkill(
        base_url=args.base_url,
        access_key=args.ak,
        secret_key=args.sk,
        timeout=args.timeout
    )

    if args.cmd == "create-project":
        pid = client.create_project()
        print(json.dumps({"project_id": pid}))
        return

    if args.cmd == "generate":
        result = generate_screen(
            client, args.prompt,
            project_id=args.project_id,
            output_path=args.output,
            mode=args.mode,
            model=args.model
        )
        print(json.dumps(result, ensure_ascii=False))
        if not result["success"]:
            sys.exit(1)

    if args.cmd == "batch":
        with open(args.prompts_file) as f:
            data = json.load(f)
        prompts = data.get("prompts", [])

        results = []
        for i, p in enumerate(prompts):
            name = p.get("name", f"screen{i+1}")
            filename = f"{i+1:02d}-{name}.png"
            out = os.path.join(args.output_dir, filename)
            print(f"[{i+1}/{len(prompts)}] {name} ...", end=" ", flush=True)

            result = generate_screen(
                client, p["prompt"],
                project_id=args.project_id,
                output_path=out,
                mode=args.mode,
                model=args.model
            )
            results.append(result)
            if result["success"]:
                print("✓")
            else:
                print(f"✗ {result.get('status', 'error')}")

        ok = sum(1 for r in results if r["success"])
        print(f"\nDone: {ok}/{len(prompts)} generated")
        if ok < len(prompts):
            sys.exit(1)

if __name__ == "__main__":
    main()
