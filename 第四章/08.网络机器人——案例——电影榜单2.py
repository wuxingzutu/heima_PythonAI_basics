import requests
import csv
import re
from lxml import html

# 常量 一般全大写
MOVIE_LIST_FILE = "csv_data/movie_list.csv"
MOVIE_LIST_FILE2 = "csv_data/movie_list2.csv"
TMDB_BASE_URL = "https://www.themoviedb.org"
TMDB_TOP_URL = "https://www.themoviedb.org/movie/top-rated" # 默认访问第一页
TMDB_TOP_URL2 = "https://www.themoviedb.org/discover/movie/items"

# 年份规格化
def get_movie_year(movie_year):
    year = movie_year[0].strip() if movie_year else ''
    return year.replace("(", "").replace(")", "")

# 上映时间规格化
def get_movie_data(movie_date):
    data = movie_date[0].strip() if movie_date else ''
    return re.search(r"\d{4}-\d{2}-\d{2}", data).group()

# 片长规格化 统一转化为分钟
def get_movie_duration(movie_duration):
    duration = movie_duration[0].strip() if movie_duration else ''
    h_search = re.search(r"(\d+)h", duration) # 分组 '\d+' 'h'
    m_search = re.search(r"(\d+)m", duration)
    h = int(h_search.group(1)) if h_search else 0 # group(1) 获取匹配项中的第1个分组
    m = int(m_search.group(1)) if m_search else 0
    return h * 60 + m


def get_movie_info(movie_info_url):
    # 1.发送请求,获取数据
    movie_response = requests.get(movie_info_url,timeout=5)
    print(f"发送请求{movie_info_url},获取电影详情数据...")


    # 2.解析数据
    movie_doc = html.fromstring(movie_response.text)
    movie_name = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/h2/a/text()") # 标题
    movie_year = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/h2/span/text()") # 年份
    movie_date = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/div/span[@class = 'release']/text()") # 上映时间
    movie_tags = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/div/span[@class = 'genres']/a/text()") # 类型
    movie_duration = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/div/span[@class = 'runtime']/text()") # 片长
    movie_score = movie_doc.xpath("//*[@id='consensus_pill']/div/div[1]/div/div/@data-percent") # 评分
    movie_language = movie_doc.xpath("//*[@id='media_v4']/div/div/div[2]/div/section/div[1]/div/section[1]/p[3]/text()") # 语言
    movie_director = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[3]/ol/li[1]/p[1]/a/text()") #  导演
    movie_novel = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[3]/ol/li[2]/p[1]/a/text()") # 原著作者
    movie_slogan = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[3]/h3[@class = 'tagline']/text()") # 宣传语
    movie_overview = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[3]/div/p/text()") # 简介

    # 3.返回电影详情 >封装到字典中
    movie_info = {
        "电影名称": movie_name[0].strip() if movie_name else '',
        "年份" : get_movie_year(movie_year),
        "上映时间" : get_movie_data(movie_date),
        "类型" : ",".join(movie_tags) if movie_tags else '',
        "片长" : get_movie_duration(movie_duration),
        "评分" : movie_score[0].strip() if movie_score else '',
        "语言" : movie_language[0].strip() if movie_language else '',
        "导演" : ",".join(movie_director) if movie_director else '',
        "原作者" : ",".join(movie_novel) if movie_novel else '',
        "宣传语" : movie_slogan[0].strip() if movie_slogan else '',
        "简介" : movie_overview[0].strip() if movie_overview else ''

    }
    return movie_info

# 保存电影数据到csv文件
def save_info(all_movies_info):
    with open(MOVIE_LIST_FILE2, "w", encoding="utf-8", newline="") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames= ["电影名称", "年份", "上映时间", "类型", "片长", "评分", "语言", "导演", "原作者", "宣传语", "简介"])
        writer.writeheader() # 写入表头
        writer.writerows(all_movies_info) # 写入数据

# 主函数, 定义核心逻辑
def main():
    all_movies_info = [] # 存储所有电影数据
    for page in range(1, 6): # 循环5页共100个电影数据
        # 1.发送请求,获取高分电影榜单数据
        if page == 1:
            response = requests.get(TMDB_TOP_URL, timeout=5)
        else:
            response = requests.post(TMDB_TOP_URL2,
                                    f"air_date.gte=&air_date.lte=&certification=&certification_country=CN&debug=&first_air_date.gte=&first_air_date.lte=&include_adult=false&include_softcore=false&latest_ceremony.gte=&latest_ceremony.lte=&page={page}&primary_release_date.gte=&primary_release_date.lte=&region=&release_date.gte=&release_date.lte=2026-09-23&show_me=everything&sort_by=vote_average.desc&vote_average.gte=0&vote_average.lte=10&vote_count.gte=300&watch_region=CN&with_genres=&with_keywords=&with_networks=&with_origin_country=&with_original_language=&with_watch_monetization_types=&with_watch_providers=&with_release_type=&with_runtime.gte=0&with_runtime.lte=400",
                                     timeout=5)
        print(f"发送请求page{page},获取TMDB电影榜单数据...")

        # 2.解析数据,获取电影列表
        doc = html.fromstring(response.text)
        movie_list = doc.xpath("//*[@class = 'page_wrapper']/div[@class = 'card style_1']")

        # 3.遍历电影列表,获取电影详情
        for movie in movie_list:
            movie_urls = movie.xpath("./div/div/a/@href")
            if movie_urls:
                # 电影详情url
                movie_info_url = TMDB_BASE_URL + movie_urls[0]
                # 发送请求,获取电影详情
                movie_info = get_movie_info(movie_info_url)
                all_movies_info.append(movie_info)

    # 4.保存数据,保存为csv文件
    print("保存数据到csv文件中...")

    save_info(all_movies_info)


if __name__ == '__main__':
    main()