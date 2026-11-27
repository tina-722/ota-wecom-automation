import argparse
from data_fetcher import fetch_data
from data_processor import group_issues, format_alert
from wecom_notifier import notify

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--live", action="store_true", help="Use an authorized compatible API")
    parser.add_argument("--send", action="store_true", help="Explicitly enable WeCom delivery")
    args = parser.parse_args()
    groups = group_issues(fetch_data(args.live))
    notify(format_alert(groups), args.send)

if __name__ == "__main__":
    main()
