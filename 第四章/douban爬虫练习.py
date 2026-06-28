import requests
import csv
from lxml import html
import time
import random
import re

TOP_250_URL = "https://movie.douban.com/top250"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
}


def clean_text(text):
    """清理文本中的 &nbsp; 和多余空格"""
    if not text:
        return ''
    # 将 &nbsp; 替换为空格
    text = text.replace('&nbsp;', ' ')
    # 去除首尾空格
    text = text.strip()
    # 将多个连续空格替换为一个
    text = re.sub(r'\s+', ' ', text)
    return text


def main():
    all_movies = []

    # 爬取 10 页（250 部电影）
    for page in range(1, 11):
        print(f"\n{'=' * 50}")
        print(f"正在爬取第 {page} 页...")
        print(f"{'=' * 50}")

        url = f"{TOP_250_URL}?start={(page - 1) * 25}"
        response = requests.get(url, timeout=10, headers=HEADERS)

        if '加载中' in response.text:
            print("⚠️  检测到反爬，停止爬取")
            break

        doc = html.fromstring(response.text)
        movie_list = doc.xpath("//ol[@class='grid_view']/li")

        for i, movie in enumerate(movie_list, 1):
            # 调试输出
            test_title = movie.xpath(".//div[@class='hd']//span[@class='title'][1]/text()")
            print(f"处理第 {i} 个：{test_title[0] if test_title else 'Unknown'}")

            # 1. 排名
            rank_em = movie.xpath(".//div[@class='pic']//em/text()")
            rank = rank_em[0] if rank_em else ''
            print(f"  排名：{rank}")

            # 2. 电影名称
            title_cn = movie.xpath(".//div[@class='hd']//span[@class='title'][1]/text()")
            title_en = movie.xpath(".//div[@class='hd']//span[@class='title'][2]/text()")
            title = (clean_text(title_cn[0]) if title_cn else '') + (clean_text(title_en[0]) if title_en else '')

            # 3. 导演和主演
            info_p = movie.xpath(".//div[@class='bd']/p[1]")
            if info_p and info_p[0].text:
                director_actor = clean_text(info_p[0].text)
            else:
                director_actor = ''

            # 4. 年份、国家、类型 - 从第二个 p 标签获取，但只取第一个文本节点
            year_p_texts = movie.xpath(".//div[@class='bd']/p[2]/text()")
            if year_p_texts:
                # 第一个文本节点包含年份、地区、类型
                year_country_genre = clean_text(year_p_texts[0])
            else:
                year_country_genre = ''
            print(f"  类型：{year_country_genre}")

            # 5. 评分
            score = movie.xpath(".//span[@property='v:average']/text()")
            score = score[0] if score else ''

            # 6. 评价人数
            votes_span = movie.xpath(".//div[@class='bd']//span[contains(text(), '人评价')]/text()")
            votes = votes_span[0] if votes_span else ''
            if votes:
                votes = votes.replace('人评价', '').strip()
            print(f"  评价人数：{votes}")

            # 7. 简介/一句话评价 - 直接找 span[@class='inq']
            quote_span = movie.xpath(".//span[@class='inq']/text()")
            quote = quote_span[0] if quote_span else ''
            print(f"  简介：{quote}")

            movie_info = {
                "排名": rank,
                "电影名称": title,
                "导演主演": director_actor,
                "年份地区类型": year_country_genre,
                "评分": score,
                "评价人数": votes,
                "一句话评价": quote,
            }

            all_movies.append(movie_info)

        # 随机延时
        time.sleep(random.uniform(2, 4))

    # 保存到 CSV
    print(f"\n{'=' * 50}")
    print(f"爬取完成！共获取 {len(all_movies)} 部电影")
    print(f"{'=' * 50}")

    if all_movies:
        save_to_csv(all_movies)


def save_to_csv(movies):
    filename = 'douban_top250.csv'
    with open(filename, 'w', encoding='utf-8', newline='') as f:
        fieldnames = ["排名", "电影名称", "导演主演", "年份地区类型", "评分", "评价人数", "一句话评价"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(movies)
    print(f"数据已保存到：{filename}")


if __name__ == '__main__':
    main()
