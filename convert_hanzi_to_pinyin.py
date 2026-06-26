from pypinyin import pinyin, Style

source_input="""
张利强
张健
董玉强
徐涛
张荣启
纪晓乐
范磊波
夏致昊
王方圆
刘志强
白首骏
安京玲
赵军杰
史祥鹏
朱海楠
林阳
陈永坤
王运达
吕伟平
温国强
卜凡成
吴琼
李梦岚
李洪兴
李博文
步学剑
黄晋健
马勇
从继通
夏婷
邸学锋
张恒毅
李凯文
付金星
林泽琛
李娅楠
柳伯韬
雷小创
陈振
刘积磊
张利强
张健
董玉强
徐涛
张荣启
纪晓乐
范磊波
夏致昊
王方圆
刘志强
白首骏
安京玲
赵军杰
史祥鹏
朱海楠
林阳
陈永坤
王运达
吕伟平
温国强
卜凡成
吴琼
李梦岚
李洪兴
李博文
步学剑
黄晋健
马勇
从继通
夏婷
邸学锋
张恒毅
李凯文
付金星
林泽琛
李娅楠
柳伯韬
雷小创
陈振
刘积磊
"""

lines = source_input.split("\n")
for line in lines:
    line = line.strip()
    if line == "":
        continue
    
    pinyin_single = pinyin(line, style=Style.NORMAL)
    pinyin_str = ''.join([p[0] for p in pinyin_single])
    print( pinyin_str)
# # 单个汉字转换
# hanzi = '汉字'
# pinyin_single = pinyin(hanzi, style=Style.NORMAL)  # 返回列表形式，每个元素是元组（拼音，声调）
# print(pinyin_single)  # 输出例如：[('hàn', '4'), ('zì', '4')]

# # 整个字符串转换
# hanzi_str = '你好世界'
# pinyin_str = ' '.join([p[0] for p in pinyin(hanzi_str, style=Style.NORMAL)])  # 将结果拼接成字符串，拼音之间用空格分隔
# print(pinyin_str)  # 输出例如：ni3 hao3 shi4 jie4
