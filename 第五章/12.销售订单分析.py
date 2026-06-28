"""
销售订单数据分析
功能：读取销售数据，生成4个子图的分析可视化
- 每天销售额变化（折线图）
- 不同城市累计销售数量（柱状图）
- 不同产品类型订单比例（饼图）
- 不同支付方式订单比例（饼图）
"""
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from pandas import Series


def load_and_clean_data(file_path: str) -> pd.DataFrame:
    """
    加载并清洗销售数据
    
    Args:
        file_path: CSV文件路径
        
    Returns:
        清洗后的DataFrame
    """
    # 读取数据
    data = pd.read_csv(
        file_path,
        usecols=['产品类别', '销售数量', '单价', '客户所在城市', '订单日期', '支付方式']
    )
    
    # 异常检测
    print(f"重复数据数量: {data.duplicated().sum()}")
    print(f"缺失值统计:\n{data.isnull().sum()}")
    print(f"单价小于0的数据:\n{data[data['单价'] < 0]}")
    
    # 异常处理
    # 1. 将单价取绝对值（处理负数异常）
    data['单价'] = data['单价'].abs()
    
    # 2. 统一日期格式（将 '/' 替换为 '-'）
    data['订单日期'] = data['订单日期'].str.replace('/', '-')
    
    # 3. 计算销售额
    data['销售额'] = data['销售数量'] * data['单价']
    
    # 4. 将订单日期转换为datetime类型
    data['订单日期'] = pd.to_datetime(data['订单日期'])
    
    return data


def analyze_daily_sales(data: pd.DataFrame) -> tuple[list, list]:
    """
    分析每天的销售额变化
    
    Args:
        data: 清洗后的DataFrame
        
    Returns:
        (日期列表, 销售额列表)
    """
    # 按日期分组统计销售额
    daily_sales = data.groupby('订单日期')['销售额'].sum()
    
    x = daily_sales.index.tolist()
    y = daily_sales.values.tolist()
    
    return x, y


def analyze_city_sales(data: pd.DataFrame) -> tuple[list, list]:
    """
    分析不同城市的累计销售数量
    
    Args:
        data: 清洗后的DataFrame
        
    Returns:
        (城市列表, 销售数量列表)
    """
    # 去除缺失值后按城市分组统计销售数量
    city_sales = data.dropna().groupby('客户所在城市')['销售数量'].sum()
    
    x = city_sales.index.tolist()
    y = city_sales.values.tolist()
    
    return x, y


def analyze_category_orders(data: pd.DataFrame) -> tuple[list, list]:
    """
    分析不同产品类型的订单数量
    
    Args:
        data: 清洗后的DataFrame
        
    Returns:
        (产品类型列表, 订单数量列表)
    """
    # 按产品类型分组统计订单数量
    category_orders = data.groupby('产品类别')['产品类别'].count()
    
    x = category_orders.index.tolist()
    y = category_orders.values.tolist()
    
    return x, y


def analyze_payment_methods(data: pd.DataFrame, threshold: float = 0.05) -> tuple[list, list]:
    """
    分析不同支付方式的订单比例，并将小比例支付方式合并为"其他"
    
    Args:
        data: 清洗后的DataFrame
        threshold: 阈值，小于该比例的支付方式将被合并为"其他"（默认5%）
        
    Returns:
        (支付方式列表, 订单数量列表)
    """
    # 按支付方式分组统计订单数量
    pay_types = data.groupby('支付方式')['支付方式'].count()
    
    # 计算总订单数
    total_orders = pay_types.sum()
    
    # 分离大数据和小数据
    large_types: Series = pay_types.loc[pay_types > total_orders * threshold]
    small_types: Series = pay_types.loc[pay_types <= total_orders * threshold]
    
    # 如果有小数据，合并到"其他"
    if small_types.shape[0] > 0:
        large_types['其他'] = small_types.sum()
    
    x = large_types.index.tolist()
    y = large_types.values.tolist()
    
    return x, y


def plot_daily_sales(ax: plt.Axes, x: list, y: list) -> None:
    """
    绘制每天销售额变化折线图
    
    Args:
        ax: matplotlib Axes对象
        x: 日期列表（datetime类型）
        y: 销售额列表
    """
    ax.plot(x, y, color='g', label='销售额')
    ax.set_xlabel('订单日期')
    ax.set_ylabel('销售额')
    ax.set_title('每天销售额的变化', fontsize=20)
    ax.grid(True, alpha=0.5, linestyle='--')
    
    # 设置x轴刻度为月份
    ax.xaxis.set_major_locator(mdates.MonthLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y/%m'))
    
    # 设置y轴刻度
    ax.set_yticks([i for i in range(0, 120000, 10000)])
    
    # 调整显示参数
    ax.tick_params(axis='x', rotation=45)
    ax.set_ylim(bottom=0)  # y轴从0开始
    ax.margins(x=0)  # 去掉x轴边距


def plot_city_sales(ax: plt.Axes, x: list, y: list) -> None:
    """
    绘制不同城市累计销售数量柱状图
    
    Args:
        ax: matplotlib Axes对象
        x: 城市列表
        y: 销售数量列表
    """
    ax.bar(x, y, color='g', label='销售数量', width=0.5)
    ax.set_xlabel('客户所在城市')
    ax.set_ylabel('销售数量')
    ax.set_title('不同城市的累计销售数量', fontsize=20)
    ax.grid(True, alpha=0.5, linestyle='--')
    ax.margins(x=0.05)
    ax.tick_params(axis='x', rotation=45)
    ax.set_yticks([i for i in range(0, 450, 50)])


def plot_category_pie(ax: plt.Axes, x: list, y: list) -> None:
    """
    绘制不同产品类型订单比例饼图
    
    Args:
        ax: matplotlib Axes对象
        x: 产品类型列表
        y: 订单数量列表
    """
    ax.pie(y, labels=x, autopct='%1.1f%%', startangle=90)
    ax.set_title('不同产品类型对应的订单比例', fontsize=20)
    ax.legend(loc='lower center', ncol=3, bbox_to_anchor=(0.5, -0.1))


def plot_payment_pie(ax: plt.Axes, x: list, y: list) -> None:
    """
    绘制不同支付方式订单比例饼图
    
    Args:
        ax: matplotlib Axes对象
        x: 支付方式列表
        y: 订单数量列表
    """
    ax.pie(y, labels=x, autopct='%1.1f%%', startangle=90)
    ax.set_title('不同支付方式对应的订单比例', fontsize=20)
    ax.legend(loc='lower center', ncol=2, bbox_to_anchor=(0.5, -0.1))


def create_visualization(data: pd.DataFrame, output_path: str = 'data/销售订单分析.png') -> None:
    """
    创建完整的可视化图表（2x2子图）
    
    Args:
        data: 清洗后的DataFrame
        output_path: 图片保存路径
    """
    # 设置中文字体
    plt.rcParams['font.sans-serif'] = ['SimHei']
    
    # 创建2x2子图
    fig, ax = plt.subplots(2, 2, figsize=(16, 12), dpi=100, constrained_layout=True)
    
    # 获取四个子图
    ax1: plt.Axes = ax[0, 0]
    ax2: plt.Axes = ax[0, 1]
    ax3: plt.Axes = ax[1, 0]
    ax4: plt.Axes = ax[1, 1]
    
    # 1. 每天销售额变化
    x1, y1 = analyze_daily_sales(data)
    plot_daily_sales(ax1, x1, y1)
    
    # 2. 不同城市累计销售数量
    x2, y2 = analyze_city_sales(data)
    plot_city_sales(ax2, x2, y2)
    
    # 3. 不同产品类型订单比例
    x3, y3 = analyze_category_orders(data)
    plot_category_pie(ax3, x3, y3)
    
    # 4. 不同支付方式订单比例
    x4, y4 = analyze_payment_methods(data)
    plot_payment_pie(ax4, x4, y4)

    
    # 保存图片
    plt.savefig(output_path)
    print(f"\n图表已保存到: {output_path}")
    
    # 显示图表
    plt.show()


def main():
    """主函数：执行完整的数据分析流程"""
    # 1. 加载和清洗数据
    print("=" * 50)
    print("正在加载销售数据...")
    print("=" * 50)
    data = load_and_clean_data('data/sales.csv')
    print(f"\n数据加载完成，共 {len(data)} 条记录")
    
    # 2. 显示数据概览
    print("\n数据预览：")
    pd.set_option('display.max_columns', None)
    pd.set_option('display.max_rows', 10)
    print(data.head())
    
    # 3. 创建可视化
    print("\n" + "=" * 50)
    print("正在生成可视化图表...")
    print("=" * 50)
    create_visualization(data)
    print("\n分析完成！")


if __name__ == '__main__':
    main()
