# 📰 每日简报 · Muse Daily Brief

每天北京时间 **08:00 / 20:00** 左右，自动收集科技/AI、英美留学、电子信息与 AI 专业、学术论文、GitHub 热门、NBA（火箭 & 独行侠）和国际新闻，交给 DeepSeek 用中文筛选、总结，然后：

- 📱 发布到手机网页：**https://z94390720-boop.github.io/muse-daily-brief/**
- 📧 发到你的邮箱（QQ 邮箱 SMTP）
- 🤖 保存为 [`briefs/latest.md`](briefs/latest.md)，方便 Muse 连接 GitHub 后直接读取（说明见 [MUSE.md](MUSE.md)）

全部跑在 GitHub Actions 上，**不需要电脑开机，也不需要服务器**。

---

## 一次性设置

### 1. 填写密钥（GitHub Secrets）

打开仓库 → **Settings → Secrets and variables → Actions → New repository secret**，添加：

| 名称 | 内容 |
| --- | --- |
| `DEEPSEEK_API_KEY` | DeepSeek 的 API Key（https://platform.deepseek.com/api_keys） |
| `QQ_EMAIL` | 发信用的 QQ 邮箱（如 `12345678@qq.com`） |
| `QQ_SMTP_PASSWORD` | QQ 邮箱 16 位 **SMTP 授权码**（不是 QQ 登录密码） |
| `MAIL_TO` | 收件邮箱（可填 QQ 邮箱、Gmail 等任意邮箱，多个用英文逗号分隔；不填默认发给 `QQ_EMAIL`） |

**怎么拿 QQ 邮箱 SMTP 授权码：**
1. 打开 https://mail.qq.com 登录 QQ 邮箱
2. 点顶部 **设置 → 账号与安全（或「账户」）→ 安全设置**
3. 找到 **POP3/IMAP/SMTP/Exchange/CardDAV 服务**，开启 **IMAP/SMTP 服务**（已开启则点 **生成授权码**），按提示验证后复制生成的 16 位授权码，填到 `QQ_SMTP_PASSWORD`

### 2. 把网页添加到 iPhone 主屏幕

用 **Safari** 打开 https://z94390720-boop.github.io/muse-daily-brief/ → 点底部「分享」按钮 → **添加到主屏幕**。之后它就像一个 App 一样。

### 3. 让 Muse 读取简报

在 Muse 里 **Settings → Connectors** 连接 GitHub，授权这个仓库，然后可以对 Muse 说：

> 读一下我的 GitHub 仓库 z94390720-boop/muse-daily-brief 里的 MUSE.md，以后我问你今天的资讯，就去读 briefs/latest.md。

还可以让 Muse 设定一个定时任务：

> 每天早上 8:30 读取 z94390720-boop/muse-daily-brief 的 briefs/latest.md，挑出跟我留学申请和火箭、独行侠最相关的 3 件事提醒我；发现申请截止日期或签证政策变化就帮我加到提醒事项里。

---

## 日常使用

- **马上生成一期**：GitHub App → 本仓库 → Actions → 每日简报 → Run workflow
- **改信息源、关键词、条数、关注球队**：编辑 [`config.yaml`](config.yaml)，里面每一项都有中文注释
- **改推送时间**：编辑 [`.github/workflows/brief.yml`](.github/workflows/brief.yml) 里的 `cron`（用的是 UTC 时间，北京时间减 8 小时）

## 本地运行（可选）

```powershell
python -m venv .venv
.\.venv\Scripts\pip install -r requirements.txt
# 在项目根目录新建 .env，写 DEEPSEEK_API_KEY=xxx（这个文件不会被上传）
.\.venv\Scripts\python -m brief.main --no-email --dry-run
```

参数：`--no-ai` 不调用 AI，`--no-email` 不发邮件，`--dry-run` 不记录已推送的内容，`--only nba,tech` 只跑指定板块。

## 项目结构

```
config.yaml              信息源与偏好配置
brief/collect.py         各类信息源的抓取（RSS、Google News、HN、GitHub Trending、arXiv、HF Papers、ESPN）
brief/summarize.py       DeepSeek 中文筛选与总结
brief/render.py          生成 Markdown / 手机网页 / 邮件
brief/main.py            主流程
briefs/                  每一期的 Markdown（latest.md 是最新的）
data/briefs/             每一期的结构化 JSON
data/seen.json           去重记录
.github/workflows/       定时任务
```

## 费用

GitHub Actions 和 Pages 对公开仓库免费；DeepSeek 每天两期，大约只要几分钱人民币。
