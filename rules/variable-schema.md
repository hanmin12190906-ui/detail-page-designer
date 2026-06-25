# 变量字段规范

## 详情页变量 Schema

```json
{
  "brand": {
    "chinese_name": "",
    "english_name": "",
    "logo_style": "",
    "color_style": ""
  },
  "product": {
    "category": "",
    "specific_type": "",
    "name": "",
    "standard_name": "",
    "package_form": ""
  },
  "specification": {
    "size": "",
    "capacity": "",
    "weight": "",
    "quantity": "",
    "variants": []
  },
  "selling_points": [],
  "price_range": "",
  "style_direction": "",
  "page_count": 10,
  "ratio": "3:4",
  "output_dir": "./output"
}
```

## 变量提取优先级

1. 用户明确提供的 → 优先使用
2. 产品链接/图片可识别的 → 标注可信度
3. 品类常识可合理补齐的（构图、比例、氛围）→ 自动补齐
4. 无法获取且不可推测的 → 标注"未提供"

## 不可无根据补齐的字段

- 品牌名
- 产品名
- 真实功效
- 成分
- 价格
- 活动时间
- 规格
- 未出现在资料中的卖点
