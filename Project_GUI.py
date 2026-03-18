def show():
    result_window = Toplevel(window)
    result_window.title('에브리타임 이슈 키워드 분석 결과 창')

    name = StringVar()
    name.set("이슈 키워드 그룹")
    name_label = Label(result_window, textvariable=name, font=NanumBarunGothic18, height=2)
    name_label.grid(row=0, column=0, columnspan=99)

    result = []
    rank = 1
    with open('result.txt', 'r', encoding='utf-8') as result_file:
        for r in result_file:
            tmp_dict = ast.literal_eval(r)
            tmp_dict['rank'] = rank
            result.append(tmp_dict)
            rank += 1
    
    result_rank = []
    keywords = []
    buttons = []

    menu = [Label(result_window, text=i) for i in ['순위', '키워드', '여론']]
    menu[0].grid(row=1, column=0)
    menu[1].grid(row=1, column=1)
    menu[2].grid(row=1, column=2)
    Label(result_window, width=2).grid(row=1, column=3)
    
    for i in range(len(result)):
        tmp_row = i+2
        info = result[i]
        result_rank.append(Label(result_window, text=str(info['rank']), width=8))
        result_rank[i].grid(row=tmp_row, column=0)
        keywords.append(Label(result_window, text=', '.join(info['keyword']), width=25, height=2))
        keywords[i].grid(row=tmp_row, column=1)
        buttons.append(Button(result_window, text='키워드 여론', width=9, command=lambda i=i: show_feeling(result, i)))
        buttons[i].grid(row=tmp_row, column=2)
    Label(result_window).grid(row=99)        

    result_window.mainloop()

def show_feeling(result, i):
    info = result[i]
    feeling_window = Toplevel(window)
    feeling_window.title('여론의 의견')

    info = info.copy()
    
    my_labels = ['긍정', '부정']
    pie_size = [info['긍정'], info['부정']]
    my_colors = ['deepskyblue', 'salmon']

    figure = plt.Figure(figsize=(8, 6), dpi=100)
    ax = figure.add_subplot(111)
    ax.set_title('이슈 키워드의 여론 감정')
    ax.pie(pie_size, colors=my_colors, labels=my_labels, autopct='%1.1f%%', shadow=True, startangle=90)
    chart_type = FigureCanvasTkAgg(figure, feeling_window)
    chart_type.get_tk_widget().grid(row=1, column=0, columnspan=99)
    
    feeling_window.mainloop()

from tkinter import *
import tkinter.font as font
import ast
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.font_manager as fm
from pandas import DataFrame

#nbg_path = 'C:/Windows/Fonts/NanumbarunGothic.ttf'
#matp_nbg = fm.FontProperties(fname=nbg_path).get_name()
#plt.rcParams['font.family'] = matp_nbg
plt.rc('font', family='NanumbarunGothic')

window = Tk()

NanumBarunGothic11 = font.Font(family='NanumbarunGothic', size=11)
NanumBarunGothic18 = font.Font(family='NanumbarunGothic', size=18)

window.option_add("*font", NanumBarunGothic11)
window.title('성균관대학교 에브리타임 이슈 키워드')

name = StringVar()
name.set("성균관대학교 에브리타임 이슈 키워드")
name_label = Label(window, textvariable=name, font=NanumBarunGothic18, width=30, height=2)
name_label.grid(row=0, column=0, columnspan=99)

show_button = Button(window, text='현재 이슈 키워드 보기', command=show, width=15)
show_button.grid(row=1, column=0, columnspan=99)

Label(window).grid(row=2)

window.mainloop()
