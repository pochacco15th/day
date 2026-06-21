import csv
import requests
from bs4 import BeautifulSoup

# ============================
# 通用爬虫模板（可复用）
# ============================

# 目标网址
# 注意：这里要换成你要爬取的网站地址
URL = "https://example.com"

# 请求头（模拟浏览器）
# 说明：有些网站会检查 User-Agent，通常要自己去网页里查看是否需要加上这些信息
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"
}


def get_page_html(url=URL, headers=HEADERS):
    """
    获取网页源码。
    返回：网页 HTML 文本
    """
    response = requests.get(url, headers=headers, timeout=15)
    response.raise_for_status()  # 如果请求失败，直接报错
    return response.text


def parse_html(html):
    """
    用 BeautifulSoup 解析 HTML。
    返回：soup 对象
    """
    return BeautifulSoup(html, "lxml")


def extract_items(soup):
    """
    从页面中提取数据列表。
    说明：这里的选择器需要你自己去网页源码/开发者工具里找。
    返回：列表形式的数据
    """
    # 需要自己去网页里查找的内容：
    # 1. 每个数据块的父级标签（例如某个 div、li）
    # 2. 每个数据块里标题/链接/评分等具体位置
    # 3. 这些内容对应的 class、id 或标签结构
    items = soup.select(".item")  # 这里是模板示例，实际要按网页改
    data = []

    for item in items:
        # 这里要自己去网页里确认：标题具体放在哪个标签里
        title = item.select_one(".title")
        title_text = title.get_text(strip=True) if title else ""

        # 这里要自己去网页里确认：链接具体放在哪个 a 标签里
        link = item.select_one("a")
        link_url = link.get("href") if link else ""

        data.append({
            "title": title_text,
            "link": link_url
        })

    return data


def save_to_csv(data, filename="result.csv"):
    """
    将数据保存到 CSV 文件。
    说明：如果你要保存更多字段，
    需要自己去网页里确认每个字段的具体内容，再把字段名加进去。
    """
    with open(filename, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=data[0].keys() if data else [])
        writer.writeheader()
        writer.writerows(data)

    print(f"已保存到 {filename}")


def main():
    # 1. 获取网页源码
    html = get_page_html()

    # 2. 解析网页
    soup = parse_html(html)

    # 3. 提取数据
    data = extract_items(soup)

    # 4. 打印结果
    for item in data:
        print(item)

    # 5. 保存结果
    save_to_csv(data)


if __name__ == "__main__":
    main()
