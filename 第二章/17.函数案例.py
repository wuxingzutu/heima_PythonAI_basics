# 案例一 定义一个函数计算三角形的面积
def triangel_area(b, h):
    """
    根据输入的底和高计算三角形的面积
    :param b: 底
    :param h: 高
    :return: 三角形的面积
    """
    return b * h / 2


print("底30,高20的三角形的面积为:", triangel_area(30, 20))


# 案例二 定义一个函数计算字符串中元音字母个数
def vowel_letter_num(s):
    """
    返回输入字符串中元音字母的个数
    :param s: 字符串
    :return: 元音字母个数
    """
    count = 0
    s = s.lower()
    for c in s:
        if c in 'aeiou':
            count += 1
    return count
num = vowel_letter_num("vwinvwAAAuishoianv")
print(num)

def cal_score(score_list):
    """
    计算传入的成绩列表中的最高分 最低分 平均分
    :param score_list: 成绩列表
    :return: 最高分 最低分 平均分
    """
    max_score = max(score_list)
    min_score = min(score_list)
    avg_score = round(sum(score_list) / len(score_list), 1)
    return max_score, min_score, avg_score
s_list = [522,655,622,455,503,676]
max_score, min_score, avg_score = cal_score(s_list)
print(f"最高分:{max_score}最低分:{min_score}平均分:{avg_score}")