"""Craigslist API 示例（Craigslist API in Python）。

  python main.py search "standing desk" --out listings.csv # 搜信息 / search
  python main.py listing "<信息链接>" --out listing.json   # 信息详情 / listing
  python main.py suggest bik                               # 联想词 / suggestions
  python main.py areas --out areas.csv                     # 城市分站 / areas
"""
import argparse

from everyinfra import fetch, report

COUNTRYS = ["anchorage", "atlanta", "austin", "baltimore", "boston", "calgary", "charlotte", "chicago", "cincinnati", "cleveland", "columbus", "dallas", "denver", "detroit", "edmonton", "hartford", "honolulu", "houston", "indianapolis", "kansascity", "lasvegas", "losangeles", "miami", "milwaukee", "minneapolis", "montreal", "nashville", "newhaven", "newyork", "orlando", "ottawa", "philadelphia", "phoenix", "pittsburgh", "portland", "providence", "raleigh", "richmond", "sacramento", "salem", "saltlakecity", "sanantonio", "sandiego", "seattle", "sfbay", "stlouis", "tampa", "toronto", "vancouver", "washingtondc"]
CATEGORYS = ["cars_trucks", "community", "electronics", "events", "for_sale", "furniture", "gigs", "housing_apartments_houses", "housing_rooms_shares", "housing_sublets_temporary", "jobs", "resumes", "services"]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="按关键词搜信息 / search listings")
    s.add_argument("keyword")
    s.add_argument("--country", choices=COUNTRYS, help="城市分站，如 newyork、sfbay / city site")
    s.add_argument("--category", choices=CATEGORYS, help="分类 / category")
    l = sub.add_parser("listing", help="信息详情 / one listing")
    l.add_argument("url")
    su = sub.add_parser("suggest", help="搜索联想词 / suggestions")
    su.add_argument("keyword")
    ar = sub.add_parser("areas", help="城市分站表 / city sites")
    for x in (s, l, su, ar):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "search":
        params = {"keyword": a.keyword, **({"country": a.country} if a.country else {}), **({"category": a.category} if a.category else {})}
        rows, charged = fetch("search", params)
    elif a.cmd == "listing":
        rows, charged = fetch("posting_detail", {"url": a.url})
    elif a.cmd == "suggest":
        rows, charged = fetch("search_suggest", {"keyword": a.keyword})
    else:
        rows, charged = fetch("areas", {})
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
