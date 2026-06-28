"""
TMDB Top 300 电影数据分析
功能：读取电影数据，生成4个子图的分析可视化
- 每年电影数量变化（折线图）
- 不同语言电影数量（柱状图）
- 不同类型电影数量（柱状图）
- 电影评分占比（饼状图）
"""
import pandas as pd
import matplotlib.pyplot as plt
from pandas import Series


def load_and_clean_data(file_path: str) -> pd.DataFrame:
    """
    加载并清洗数据
    
    Args:
        file_path: CSV文件路径
        
    Returns:
        清洗后的DataFrame
    """
    # 读取数据
    data = pd.read_csv(
        file_path,
        usecols=['电影名', '年份', '上映时间', '类型', '时长', '评分', '语言'],
        dtype={'年份': 'Int64'}
    )
    
    # 缺失值处理：用"上映时间"的前4位填充"年份"的缺失值
    data['年份'] = data['年份'].fillna(data['上映时间'].str[0:4])
    
    return data


def analyze_yearly_trend(data: pd.DataFrame) -> tuple[list, list]:
    """
    分析每年电影数量变化趋势
    
    Args:
        data: 清洗后的DataFrame
        
    Returns:
        (x轴年份列表, y轴数量列表)
    """
    # 分组统计每年的电影数量
    year_count = data.groupby('年份')['年份'].count()
    
    # 组装完整年份范围的数据（包含没有电影的年份）
    min_year = year_count.index.min()
    max_year = year_count.index.max()
    year_range = range(min_year, max_year + 1)
    
    x = [i for i in year_range]
    y = [int(year_count.get(i, 0)) for i in x]
    
    return x, y


def analyze_language_distribution(data: pd.DataFrame) -> tuple[list, list]:
    """
    分析不同语言的电影数量分布
    
    Args:
        data: 清洗后的DataFrame
        
    Returns:
        (语言列表, 对应数量列表)，按数量降序排列
    """
    # 分组统计并按数量降序排序
    language_count = data['语言'].value_counts()
    
    x = language_count.index.tolist()
    y = language_count.values.tolist()
    
    return x, y


def analyze_type_distribution(data: pd.DataFrame) -> tuple[list, list]:
    """
    分析不同类型电影的数量分布
    
    Args:
        data: 清洗后的DataFrame
        
    Returns:
        (类型列表, 对应数量列表)，按数量降序排列
    """
    # 将类型字段拆分并展开（每个单元格只包含一个类型）
    all_types = data['类型'].str.split(',').explode()
    
    # 统计各类型电影数量（value_counts默认降序）
    type_count = all_types.value_counts()
    
    x = type_count.index.tolist()
    y = type_count.values.tolist()
    
    return x, y


def analyze_score_distribution(data: pd.DataFrame, threshold: float = 0.06) -> tuple[list, list]:
    """
    分析电影评分分布，并将小比例评分合并为"其他"
    
    Args:
        data: 清洗后的DataFrame
        threshold: 阈值，小于该比例的评分将被合并为"其他"（默认6%）
        
    Returns:
        (评分列表, 对应数量列表)
    """
    # 分组统计各评分的电影数量
    score_count = data.groupby('评分')['评分'].count()
    
    # 计算总数
    total = score_count.sum()
    
    # 分离大数据和小数据
    large_scores: Series = score_count.loc[score_count >= total * threshold]
    small_scores: Series = score_count.loc[score_count < total * threshold]
    
    # 如果有小数据，合并到"其他"
    if small_scores.shape[0] > 0:
        large_scores['其他'] = small_scores.sum()
    
    scores = large_scores.index.tolist()
    score_num = large_scores.values.tolist()
    
    return scores, score_num


def plot_yearly_trend(ax: plt.Axes, x: list, y: list) -> None:
    """
    绘制每年电影数量变化折线图
    
    Args:
        ax: matplotlib Axes对象
        x: 年份列表
        y: 电影数量列表
    """
    ax.plot(x, y, color='g')
    ax.set_title('每年电影数量变化')
    ax.set_xlabel('年份')
    ax.set_ylabel('电影数量')
    ax.set_xticks(x[::10])  # 每10年显示一个刻度
    ax.set_yticks([i for i in range(0, 31, 5)])
    ax.grid(True, alpha=0.5, linestyle='--')


def plot_language_distribution(ax: plt.Axes, x: list, y: list) -> None:
    """
    绘制不同语言电影数量柱状图
    
    Args:
        ax: matplotlib Axes对象
        x: 语言列表
        y: 电影数量列表
    """
    ax.bar(x, y, color='g', width=0.7)
    ax.set_title('不同语言电影数量')
    ax.set_xlabel('语言', )
    ax.set_ylabel('电影数量')
    ax.grid(True, alpha=0.5, linestyle='--')
    ax.tick_params(axis='x', rotation=90)  # x轴标签旋转90度


def plot_type_distribution(ax: plt.Axes, x: list, y: list) -> None:
    """
    绘制不同类型电影数量柱状图
    
    Args:
        ax: matplotlib Axes对象
        x: 类型列表
        y: 电影数量列表
    """
    ax.bar(x, y, color='g', width=0.7)
    ax.set_title('不同类型电影数量')
    ax.set_xlabel('类型')
    ax.set_ylabel('电影数量')
    ax.grid(True, alpha=0.5, linestyle='--')


def plot_score_distribution(ax: plt.Axes, scores: list, score_num: list) -> None:
    """
    绘制电影评分占比饼状图
    
    Args:
        ax: matplotlib Axes对象
        scores: 评分列表
        score_num: 对应数量列表
    """
    ax.pie(score_num, labels=scores, autopct='%1.1f%%', startangle=90, radius=1.1)
    ax.set_title('电影评分占比')
    ax.legend(loc='lower center', ncol=4, bbox_to_anchor=(0.5, -0.2))


def create_visualization(data: pd.DataFrame, output_path: str = 'data/TMDB-TOP300_2.png') -> None:
    """
    创建完整的可视化图表（2x2子图）
    
    Args:
        data: 清洗后的DataFrame
        output_path: 图片保存路径
    """
    # 设置中文字体
    plt.rcParams['font.sans-serif'] = ['SimHei']
    
    # 创建2x2子图
    fig, ax = plt.subplots(2, 2, figsize=(15, 10), dpi=100)
    fig.suptitle('TMDB top 300 movies analysis', fontsize=30)
    plt.subplots_adjust(wspace=0.2, hspace=0.6)
    
    # 获取四个子图
    ax1: plt.Axes = ax[0, 0]
    ax2: plt.Axes = ax[0, 1]
    ax3: plt.Axes = ax[1, 0]
    ax4: plt.Axes = ax[1, 1]
    
    # 1. 每年电影数量变化
    x1, y1 = analyze_yearly_trend(data)
    plot_yearly_trend(ax1, x1, y1)
    
    # 2. 不同语言电影数量
    x2, y2 = analyze_language_distribution(data)
    plot_language_distribution(ax2, x2, y2)
    
    # 3. 不同类型电影数量
    x3, y3 = analyze_type_distribution(data)
    plot_type_distribution(ax3, x3, y3)
    
    # 4. 电影评分占比
    scores, score_num = analyze_score_distribution(data)
    plot_score_distribution(ax4, scores, score_num)
    
    # 保存图片
    plt.savefig(output_path)
    print(f"图表已保存到: {output_path}")
    
    # 显示图表
    plt.show()


def main():
    """主函数：执行完整的数据分析流程"""
    # 1. 加载和清洗数据
    print("正在加载数据...")
    data = load_and_clean_data('data/movies.csv')
    print(f"数据加载完成，共 {len(data)} 条记录")
    
    # 2. 检查缺失值
    print("\n缺失值统计：")
    print(data.isnull().sum())
    
    # 3. 创建可视化
    print("\n正在生成可视化图表...")
    create_visualization(data)
    print("分析完成！")


if __name__ == '__main__':
    main()
