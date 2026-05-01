from file_define import FileReader, TextFileReader, JsonFileReader
from data_define import Record
from pyecharts.charts import Bar
from pyecharts.options import *
from pyecharts.globals import ThemeType

text_file_reader = TextFileReader("C:/PyCharm/Py_Projects/2_cha/数据分析案例/2011-01-sales.txt")
json_file_reader = JsonFileReader("C:/PyCharm/Py_Projects/2_cha/数据分析案例/2011-02-sales.json")

jan_data = text_file_reader.read_data()
feb_data = json_file_reader.read_data()

all_data: list[Record] = jan_data + feb_data

# 字典key记录日期，value记录金额
data_dict = {}
for record in all_data:
    if record.date in data_dict.keys():
        data_dict[record.date] += record.money
    else :
        data_dict[record.date] = record.money

bar = Bar(init_opts=InitOpts(theme=ThemeType.LIGHT))

bar.add_xaxis(list(data_dict.keys())) #转成list，只接受list
bar.add_yaxis("销售额", list(data_dict.values()), label_opts=LabelOpts(is_show=False))
bar.set_global_opts(
    title_opts=TitleOpts(title="2011年1月和2月销售额")
)

bar.render("C:/PyCharm/Py_Projects/2_cha/数据分析案例/2011年1月和2月销售额.html")
