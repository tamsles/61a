import fontTools.afmLib
from numpy.core.records import record

from data_define import Record

class FileReader:
    def read_data(self) -> list[Record]:
        pass

class TextFileReader(FileReader):
    def __init__(self, path):
        self.path = path

    def read_data(self) -> list[Record]:
        f = open(self.path, "r", encoding="utf-8")

        record_list = []
        for line in f.readlines():
            line = line.strip()
            data_list = line.split(",")
            record = Record(data_list[0], data_list[1], int(data_list[2]), data_list[3])
            record_list.append(record)

        f.close()
        return record_list

class JsonFileReader(FileReader):
    def __init__(self, path):
        self.path = path


    def read_data(self) -> list[Record]:
        import json
        f = open(self.path, "r", encoding="utf-8")

        #整个文件是一个【】json就是load，单行json就是loads
        record_list: list[Record] = []
        data = json.load(f)
        for data_dict in data:
            record = Record(data_dict["date"], data_dict["order_id"], data_dict["money"], data_dict["province"])
            record_list.append(record)

        f.close()
        return record_list

# if __name__ == "__main__":
#     reader = TextFileReader("2011-01-sales.txt")
#     json_reader = JsonFileReader("2011-02-sales.json")
#     list1 = reader.read_data()
#     list2 = json_reader.read_data()
