"""从 jichangdongtai.com 仓库的优惠码和跑路名单数据，生成本仓库的 README.md。

用法：python3 scripts/gen_readme.py <jichangdongtai.com 仓库路径> README.md
"""
import json
import sys
from datetime import date

site, out = sys.argv[1], sys.argv[2]
d = json.load(open(f'{site}/src/data/youhuima.json'))
p = json.load(open(f'{site}/src/data/paolu.json'))
flag = lambda n: any(n in r['name'] for r in p['recent'])
S = 'https://jichangdongtai.com'
year = date.today().year
n = len(d['airports'])

rows = []
for a in d['airports']:
    name = a['name'] + (f' [⚠️ 近期有反馈]({S}/paolu-mingdan/)' if flag(a['name']) else '')
    rows.append(f"| {name} | `{a['coupon']}` | 立减 {a['couponOff']}% | ¥{a['priceFrom']:g} 起 | [查看套餐和用法]({S}/youhuima/{a['id']}/) |")

md = f"""# 机场优惠码汇总（{year}）：{n} 家机场最新优惠码与折扣

> 网站：**[jichangdongtai.com（机场动态）]({S}/)** · 机场跑路预警、优惠码、新机场与涨价公告

下面整理了 {n} 家机场目前可用的优惠码。下单时在结算页填写优惠码即可立减，一般适用于月付、季付和半年付（年付通常不能用）。每家的完整套餐、用券后价格和填写步骤，点「查看套餐和用法」。

优惠码和价格以各机场官网结算页为准，数据更新于 {d['updated']}。最新版本见 **[机场优惠码汇总]({S}/youhuima/)**。

## 优惠码一览

| 机场 | 优惠码 | 折扣 | 月付价格 | 详情 |
| --- | --- | --- | --- | --- |
""" + "\n".join(rows) + f"""

标有「⚠️ 近期有反馈」的机场，近期有用户反馈使用问题，购买前请先看 [机场跑路名单]({S}/paolu-mingdan/)。

## 用优惠码前先看

- **第一次买只买月付**：好不好用、晚高峰卡不卡，只有自己用过才知道。→ [机场买月付还是年付？]({S}/youhui/yuefu-nianfu/)
- **优惠码提示无效**：先确认有没有多打空格、套餐周期是否适用。→ [机场优惠码怎么用？]({S}/youhui/youhuima-zenmeyong/)
- **年底促销怎么买**：黑五、双十二、元旦的续费时机。→ [机场年底续费攻略]({S}/youhui/nian-di-xufei/) · [黑五优惠避坑]({S}/youhui/heiwu-youhui/)
- **新机场能不能买**：→ [新机场能买吗？买之前先看这 5 点]({S}/xinjichang/neng-mai-ma/)

## 防跑路

- [机场跑路名单]({S}/paolu-mingdan/)：近期有用户反馈问题的机场，持续更新
- [机场跑路前有哪些征兆？7 个信号提前看出来]({S}/paolu/zhengzhao/)
- [机场跑路了怎么办？订阅失效后的 5 步处理办法]({S}/paolu/paolu-zenmeban/)

---

本页内容仅供学习交流，请遵守所在地法律法规。部分链接指向的页面含推广链接。更多机场动态见 **[jichangdongtai.com]({S}/)**。
"""
open(out, 'w').write(md)
