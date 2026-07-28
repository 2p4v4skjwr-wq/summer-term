text = input("enter your text")

#删除空格
no_space = text.replace(" ","")

#替换标点符号
text_punc = no_space.replace("，",",")\
    .replace("。",".")\
    .replace("！","!")\
    .replace("？","?")

#单词大写
text_final = text_punc.upper()
print("===completed===")
print(text_final)
