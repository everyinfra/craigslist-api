# Craigslist API

[English](#english) · [中文](#中文)

## English

This repo reads public Craigslist data with Python or curl. You can search classified listings by keyword and read a listing's details, search suggestions, and the list of city sites. You need one EveryInfra API key. You do not need a Craigslist account or cookie. The same API also works as an MCP tool in Claude and Cursor. Billing is per call: these 4 capabilities cost $0.56 to $1.39 per 1,000 calls. Failed calls and empty results are not charged. The EveryInfra Craigslist API has 5 capabilities, all listed on the platform page: <https://everyinfra.com/en/craigslist-api?utm_source=github&utm_medium=example_repo&utm_campaign=craigslist-api&utm_content=en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/craigslist-api.git
cd craigslist-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py search "standing desk" --out listings.csv
python main.py listing "<listing url>" --out listing.json
python main.py suggest bik
python main.py areas --out areas.csv
```

- The `--country` option of `search` is really a city site (newyork, sfbay, toronto and so on), not a country code; `areas` lists them.
- For `listing`, pass a listing link; use the `url` from a `search` row.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=craigslist-api&utm_content=en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"craigslist","action":"search","params":{"keyword":"standing desk"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `posting_detail`, `search_suggest`, and `areas` are in [examples/curl.sh](examples/curl.sh).

### Claude and Cursor (MCP)

The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. EveryInfra runs the server, so you install no local program.

Claude Code:

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor and other clients that read `mcp.json` ([examples/mcp.json](examples/mcp.json)):

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Custom connectors in Claude on the web and desktop, and ChatGPT, accept only a URL. Enter <https://api.everyinfra.com/mcp/all>, sign in to EveryInfra when asked, and allow access. You do not need to enter a key. Full steps: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=craigslist-api&utm_content=en_mcp>

### Price

| `action` | Per 1,000 calls |
|---|---|
| `search` | $1.39 |
| `posting_detail` | $0.56 |
| `search_suggest` | $0.56 |
| `areas` | $0.56 |

- Billing is per call, about $0.00056 to $0.0014 each. Failed calls, empty results, parameter errors, and authentication failures are not charged.
- `search` is billed by the rows you ask for: every 20 rows count as one call, and blocks that come back with no rows are not charged.
- A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=craigslist-api&utm_content=en_pricing>
- Prices for the 1 other Craigslist capability are on the platform page: <https://everyinfra.com/en/craigslist-api?utm_source=github&utm_medium=example_repo&utm_campaign=craigslist-api&utm_content=en_pricing>

### Fields

These are the fields that the 4 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `search` (keyword search)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `price` | Price as a number without a currency symbol; see currency. |
| `currency` | Currency code of the price (for example CNY, USD). |
| `category` | Category: in `posting_detail` and `categories` the three-letter category code, such as bik or apa; in `search` the category name, sometimes the code. |
| `location` | Location description passed through as is; the format varies by platform. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `lat` | Latitude. |
| `lng` | Longitude. |
| `images` | Array of image links in the platform's display order; absent when there are no images. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/craigslist-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=craigslist-api&utm_content=en_fields_search>

#### `posting_detail` (post details)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `uuid` | The post's 22-character ID, the last part of its link; it can be passed as `url` to `posting_detail`. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `price` | Price as a number without a currency symbol; see currency. |
| `currency` | Currency code of the price (for example CNY, USD). |
| `price_label` | The price as shown on the post, such as $1,400. |
| `category` | Category: in `posting_detail` and `categories` the three-letter category code, such as bik or apa; in `search` the category name, sometimes the code. |
| `category_id` | Numeric ID of the category. |
| `category_name` | Name of the post's category, such as bicycles - by owner. |
| `section` | The broad section the post is in, such as for sale, housing or jobs. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `edited_at` | When the post was last edited (ISO 8601, UTC). |
| `lat` | Latitude. |
| `lng` | Longitude. |
| `city` | Host name of the city site, such as newyork, sfbay or london. |
| `subarea` | Code of the part of the city site the post is in, such as mnh for Manhattan on newyork; absent on sites that are not split. |
| `neighborhood` | The neighborhood the poster entered, such as Inwood / Wash Hts; absent when not filled in. |
| `address` | Street address the poster gave, on housing posts. |
| `images` | Array of image links in the platform's display order; absent when there are no images. |
| `image_count` | Number of images on the post, the length of `images`. |
| `attributes` | Details the poster filled in for the category, such as make, condition, bedrooms or compensation: a list of {name, label, value}, where name is the platform's attribute name and label is the name shown on the page. |
| `has_contact_info` | Whether the post includes contact details; they are not returned because the platform shows them only after a check. |
| `is_repost` | Whether the post is a repost of an earlier one by the same poster; original_posting_id then gives that earlier post's ID. |
| `original_posting_id` | ID of the earlier post this one reposts; present when is_repost is true. |
| `collected_at` | When this record was collected (ISO 8601, UTC). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/craigslist-api/posting_detail?utm_source=github&utm_medium=example_repo&utm_campaign=craigslist-api&utm_content=en_fields_posting_detail>

#### `search_suggest` (search suggestions)

| Field | Meaning |
|---|---|
| `keyword` | The suggested search term. |
| `rank` | Position of the row in the platform's order, from 1. |
| `collected_at` | When this record was collected (ISO 8601, UTC). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/craigslist-api/search_suggest?utm_source=github&utm_medium=example_repo&utm_campaign=craigslist-api&utm_content=en_fields_search_suggest>

#### `areas` (city sites)

| Field | Meaning |
|---|---|
| `city` | Host name of the city site, such as newyork, sfbay or london. |
| `area_id` | Numeric ID of the city site. |
| `name` | Name: in `areas` the city site's name, such as new york city; in `categories` the category name, such as bicycles - by owner. |
| `country_code` | Two-letter code of the city site's country, such as US or GB. |
| `state` | State or province code of the city site, such as NY or ON; absent in countries without one. |
| `lat` | Latitude. |
| `lng` | Longitude. |
| `timezone` | The city site's time zone (IANA name), such as America/New_York. |
| `subareas` | Codes of the parts the city site is split into, such as mnh and brk for newyork; absent on sites that are not split. |
| `subareas_detail` | Each part's code and name: a list of {subarea, name}. |
| `rank` | Position of the row in the platform's order, from 1. |
| `collected_at` | When this record was collected (ISO 8601, UTC). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/craigslist-api/areas?utm_source=github&utm_medium=example_repo&utm_campaign=craigslist-api&utm_content=en_fields_areas>

### FAQ

**Do I need a Craigslist account or cookie to call the API?**

No. Send the `Authorization: Bearer` header with your API key. The request body holds `platform`, `action`, and the capability parameters. You do not scan a QR code, keep a login session, or open a browser.

**How much does it cost? Are failed calls charged? Is there a free allowance?**

Billing is per call, from $0.56 per 1,000 calls. Failed calls, empty results, parameter errors, and authentication failures are not charged. A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=craigslist-api&utm_content=en_faq>

**Can I connect the Craigslist API to Claude or Cursor?**

Yes. The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. You install no local program. Setup for Claude, Cursor, ChatGPT, and Claude Code: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=craigslist-api&utm_content=en_faq>.

**What legal points apply when I use Craigslist data?**

The EveryInfra Terms of Service require you to make sure your use of the data follows applicable law and the terms of the relevant platform. Do not use the data for anything illegal or anything that violates privacy or intellectual property rights. Do not use bulk scraping for harassment, fraud, or other abuse. When you use personal information such as nicknames and avatars, keep only the fields your business needs.

**Which Craigslist data can I get?**

The EveryInfra Craigslist API has 5 capabilities:

- keyword search
- post details
- city sites
- category tree
- search suggestions

Parameters and return fields for each capability are on the platform page: <https://everyinfra.com/en/craigslist-api?utm_source=github&utm_medium=example_repo&utm_campaign=craigslist-api&utm_content=en_faq>

### Tested

Before release, we ran the 4 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py search "standing desk" --out listings.csv` | 2026-12-06 01:30 | 20 | $0.001389 |
| `python main.py listing "<listing url>" --out listing.json` | 2026-12-06 01:30 | 1 | $0.000556 |
| `python main.py suggest bik` | 2026-12-06 01:31 | 12 | $0.000556 |
| `python main.py areas --out areas.csv` | 2026-12-06 01:31 | 707 | $0.000556 |

## 中文

本仓库用 Python 或 curl 读 Craigslist 公开数据：按关键词搜分类信息，读单条信息详情、搜索联想词和城市分站表。只需一把 EveryInfra API Key，不用 Craigslist 账号和 Cookie，也能作为 MCP 工具接进 Claude、Cursor。按调用次数计费，这 4 个能力每千次 $0.56 到 $1.39，失败和空结果不收费。Craigslist 共 5 个能力：<https://everyinfra.com/craigslist-api?utm_source=github&utm_medium=example_repo&utm_campaign=craigslist-api&utm_content=zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/craigslist-api.git
cd craigslist-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py search "standing desk" --out listings.csv
python main.py listing "<信息链接>" --out listing.json
python main.py suggest bik
python main.py areas --out areas.csv
```

- `search` 的 `--country` 其实是城市分站（如 newyork、sfbay、toronto），不是国家码；可选值见 `areas`。
- `listing` 传信息链接，用 `search` 结果里的 `url`。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=craigslist-api&utm_content=zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"craigslist","action":"search","params":{"keyword":"standing desk"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`posting_detail`、`search_suggest`、`areas` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 接进 Claude、Cursor（MCP）

远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key；服务器由 EveryInfra 运行，不用装本地程序。

Claude Code：

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor 等读 `mcp.json` 的客户端（[examples/mcp.json](examples/mcp.json)）：

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Claude 网页版和桌面版的自定义连接器、ChatGPT 只能填网址：填 <https://api.everyinfra.com/mcp/all>，连接时登录 EveryInfra 并允许，不用填 Key。完整步骤见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=craigslist-api&utm_content=zh_mcp>

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $1.39 |
| 条目详情 | `posting_detail` | $0.56 |
| 搜索联想词 | `search_suggest` | $0.56 |
| 城市分站表 | `areas` | $0.56 |

- 按调用次数计费，每次约 $0.00056 到 $0.0014；失败、空结果、参数错误和鉴权失败都不收费。
- `search` 按要的条数计费，每 20 条算一次调用，没返回数据的部分不收费。
- 新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=craigslist-api&utm_content=zh_pricing>
- Craigslist 其他 1 个能力的单价见平台页 <https://everyinfra.com/craigslist-api?utm_source=github&utm_medium=example_repo&utm_campaign=craigslist-api&utm_content=zh_pricing>

### 返回字段

下面是这 4 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `search`（关键词搜索）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `price` | 价格数值，不含货币符号；币种见 currency。 |
| `currency` | 价格币种代码（如 CNY、USD）。 |
| `category` | 分类：posting_detail、categories 里是三个字母的分类代码（如 bik、apa）；search 里是分类名，有时也是这种代码。 |
| `location` | 地理位置描述，原文透传，格式随平台而异。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `lat` | 纬度。 |
| `lng` | 经度。 |
| `images` | 图片链接列表。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/craigslist-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=craigslist-api&utm_content=zh_fields_search>

#### `posting_detail`（条目详情）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `uuid` | 条目的 22 位编号（posting_detail），条目链接最后一段就是它；可以原样传给 posting_detail 的 url。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `price` | 价格数值，不含货币符号；币种见 currency。 |
| `currency` | 价格币种代码（如 CNY、USD）。 |
| `price_label` | 页面上显示的价格原文，如 $1,400（posting_detail）。 |
| `category` | 分类：posting_detail、categories 里是三个字母的分类代码（如 bik、apa）；search 里是分类名，有时也是这种代码。 |
| `category_id` | 分类的数字编号（posting_detail、categories）。 |
| `category_name` | 分类的名字，如 bicycles - by owner（posting_detail）。 |
| `section` | 条目所在的大类，如 for sale、housing、jobs（posting_detail）。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `edited_at` | 条目最后一次修改的时间（posting_detail），ISO 8601、UTC。 |
| `lat` | 纬度。 |
| `lng` | 经度。 |
| `city` | 城市分站的主机名，如 newyork、sfbay、london（posting_detail 里是条目所在的分站，areas 里是这个分站）。 |
| `subarea` | 城市分站下的子区代码，如 newyork 的 mnh（posting_detail）；没分子区的分站没有。 |
| `neighborhood` | 发帖人填的街区（posting_detail），如 Inwood / Wash Hts；没填的没有。 |
| `address` | 详细地址，原文透传。 |
| `images` | 图片链接列表。 |
| `image_count` | 条目的图片张数（posting_detail），即 images 的条数。 |
| `attributes` | 发帖人按分类填的属性（posting_detail），如品牌、车况、卧室数、薪资：[{name, label, value}]，name 是平台的属性名，label 是页面上显示的名字，value 是填的值。 |
| `has_contact_info` | 条目有没有留联系方式（posting_detail）；联系方式平台要验证才显示，这里不给。 |
| `is_repost` | 是不是同一人重发的旧条目（posting_detail）；是的话 original_posting_id 是原来那条的编号。 |
| `original_posting_id` | 重发前那一条的编号（posting_detail），is_repost 为 true 时才有。 |
| `collected_at` | 这条数据的抓取时刻（ISO 8601，UTC）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/craigslist-api/posting_detail?utm_source=github&utm_medium=example_repo&utm_campaign=craigslist-api&utm_content=zh_fields_posting_detail>

#### `search_suggest`（搜索联想词）

| 字段 | 含义 |
|---|---|
| `keyword` | 联想出的词（search_suggest）。 |
| `rank` | 这一行在平台给的顺序里的位置，从 1 开始（areas、categories、search_suggest）。 |
| `collected_at` | 这条数据的抓取时刻（ISO 8601，UTC）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/craigslist-api/search_suggest?utm_source=github&utm_medium=example_repo&utm_campaign=craigslist-api&utm_content=zh_fields_search_suggest>

#### `areas`（城市分站表）

| 字段 | 含义 |
|---|---|
| `city` | 城市分站的主机名，如 newyork、sfbay、london（posting_detail 里是条目所在的分站，areas 里是这个分站）。 |
| `area_id` | 城市分站的数字编号（areas）。 |
| `name` | 名字：areas 里是城市分站的名字（如 new york city），categories 里是分类的名字（如 bicycles - by owner）。 |
| `country_code` | 城市分站所在国家的两位代码，如 US、GB（areas）。 |
| `state` | 城市分站所在的州、省代码，如 NY、ON（areas）；没有州、省这一层的国家没有。 |
| `lat` | 纬度。 |
| `lng` | 经度。 |
| `timezone` | 城市分站的时区（areas），IANA 名字，如 America/New_York。 |
| `subareas` | 这个分站下的子区代码（areas），如 newyork 的 mnh、brk；没分子区的分站没有。 |
| `subareas_detail` | 子区代码和名字（areas）：[{subarea, name}]。 |
| `rank` | 这一行在平台给的顺序里的位置，从 1 开始（areas、categories、search_suggest）。 |
| `collected_at` | 这条数据的抓取时刻（ISO 8601，UTC）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/craigslist-api/areas?utm_source=github&utm_medium=example_repo&utm_campaign=craigslist-api&utm_content=zh_fields_areas>

### 常见问题

**调用时要不要提供 Craigslist 账号或 Cookie？**

不用，请求头带 `Authorization: Bearer` 和 API Key 就能调，请求体写 `platform`、`action` 和能力参数。不用扫码、维护登录状态，也不用开浏览器。

**怎么收费？失败了收不收钱？有免费额度吗？**

按调用次数计费，每千次 $0.56 起。失败、空结果、参数错误和鉴权失败都不收费。新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见定价页 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=craigslist-api&utm_content=zh_faq>

**能把 Craigslist 接口接进 Claude、Cursor 吗？**

能，远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key，不用装本地程序。Claude、Cursor、ChatGPT、Claude Code 配置见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=craigslist-api&utm_content=zh_faq>。

**用 Craigslist 数据要注意哪些合规问题？**

EveryInfra 服务条款要求你自行确保数据用法符合适用法律和相关平台条款，禁止用于违法、侵犯隐私或知识产权，或批量抓取用于骚扰、欺诈等恶意用途。用到昵称、头像等个人信息时，只留业务用得上的字段。

**可以拿到 Craigslist 的哪些数据？**

Craigslist 有 5 个能力：关键词搜索、条目详情、城市分站表、分类表、搜索联想词。每个能力的参数和返回字段见平台页 <https://everyinfra.com/craigslist-api?utm_source=github&utm_medium=example_repo&utm_campaign=craigslist-api&utm_content=zh_faq>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 4 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py search "standing desk" --out listings.csv` | 2026-12-06 01:30 | 20 | $0.001389 |
| `python main.py listing "<信息链接>" --out listing.json` | 2026-12-06 01:30 | 1 | $0.000556 |
| `python main.py suggest bik` | 2026-12-06 01:31 | 12 | $0.000556 |
| `python main.py areas --out areas.csv` | 2026-12-06 01:31 | 707 | $0.000556 |

`posting_detail` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "id": "7940012176",
  "title": "Kitchen Mat - 2 pieces rug combo set - BRAND NEW!",
  "text": "Brand new, sealed package!\nRolled for easy transportation (f…",
  "price": 20,
  "currency": "USD",
  "category": "hsh",
  "posted_at": "2026-12-05T16:05:07+00:00",
  "image_count": 4
}
```

<!-- company-info -->
## Company

EveryInfra LLC · 30 N Gould St, Ste N, Sheridan, WY 82801, USA · +1 (307) 418-3419 · [everyinfra.com](https://everyinfra.com)
<!-- /company-info -->

## License

MIT
