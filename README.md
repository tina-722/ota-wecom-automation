# OTA WeCom Automation

Python-based OTA product quality monitoring and automated WeCom notification demo.

## 项目简介 / Overview
面向在线旅游平台的产品质量监控场景，演示数据获取、异常筛选、负责人分组统计和企业微信预警。此公开版本使用完全虚构的数据，不包含原企业接口、账号或订单信息。

This portfolio demo illustrates API ingestion, issue filtering, grouping by owner, and WeCom notifications. It is not a production Ctrip integration.

## Architecture
```mermaid
flowchart LR
 A[Mock data or authorized API] --> B[Issue filtering]
 B --> C[Group by owner]
 C --> D[Format alert]
 D --> E[Console or WeCom]
```

## Quick start
```bash
pip install -r requirements.txt
python main.py
python -m unittest discover -s tests
```
Expected demo: two open issues across two sample teams. Closed issues are excluded.

## Optional integration
Default mode is offline and prints to the console. For an authorized compatible HTTPS API, set OTA_API_URL and OTA_API_TOKEN in your environment and run `python main.py --live`. The API must return the schema in examples/mock_data.json; an adapter may be needed for real services. To explicitly send a message, set WECHAT_WEBHOOK_URL and add `--send`. Never commit credentials. The .env.example file lists variables only; export them in your shell.

## Automation and privacy
GitHub Actions runs the mock demo and unit tests daily at 03:00 UTC and on manual dispatch. It does not contact real services. No original repository history, customer data, internal API endpoints or real webhook keys are included in this demo.

## 技术亮点 / Technical highlights
- Python, HTTP/JSON, modular data processing
- Automated quality alerts and grouped reporting
- Environment-based configuration and dry-run defaults
- GitHub Actions and unit tests

The public implementation is a sanitized demonstration of the workflow, not a claim of production deployment or AI model integration.
