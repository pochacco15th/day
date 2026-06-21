import csv
import requests
from bs4 import BeautifulSoup

# 豆瓣电影 Top250 的首页地址（第一页）
URL = "https://movie.douban.com/top250?start=0&filter="

# 模拟浏览器请求头，避免被网站拦截
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"
}


def get_top_movies(limit=10):
    """
    获取豆瓣电影 Top250 前 limit 部电影信息。
    返回一个列表，每个元素包含：排名、电影名、评分、简介、链接。
    """
    response = requests.get(URL, headers=HEADERS, timeout=15)
    response.raise_for_status()  # 如果请求失败，直接报错

    # 用 BeautifulSoup 解析 HTML
    soup = BeautifulSoup(response.text, "lxml")

    # 选择页面中的电影条目
    items = soup.select("ol.grid_view li")

    movies = []

    for index, item in enumerate(items[:limit], start=1):
        # 电影标题（可能有多个 span.title）
        title_tags = item.select("span.title")
        title = " ".join(tag.get_text(strip=True) for tag in title_tags)

        # 评分
        rating = item.select_one("span.rating_num")
        rating_text = rating.get_text(strip=True) if rating else "暂无评分"

        # 电影简介（引言）
        quote = item.select_one("span.inq")
        quote_text = quote.get_text(strip=True) if quote else ""

        # 电影详情链接
        link_tag = item.select_one("a")
        link = link_tag.get("href") if link_tag else ""

        movies.append({
            "rank": index,
            "title": title,
            "rating": rating_text,
            "quote": quote_text,
            "link": link,
        })

    return movies


def save_to_csv(movies, filename="douban_top10.csv"):
    """
    把电影信息保存到 CSV 文件中。
    """
    with open(filename, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["rank", "title", "rating", "quote", "link"]
        )
        writer.writeheader()
        writer.writerows(movies)

    print(f"已保存到 {filename}")


if __name__ == "__main__":
    # 获取前 10 个电影信息
    movies = get_top_movies(limit=10)

    # 打印结果
    for movie in movies:
        print(
            f"{movie['rank']}. {movie['title']} \n"
            f"   评分：{movie['rating']} \n"
            f"   简介：{movie['quote']} \n"
            f"   链接：{movie['link']}"
        )

    # 保存到 CSV 文件
    save_to_csv(movies)
