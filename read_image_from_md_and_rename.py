import json
import os
import random

import pandas as pd

import json
from docxtpl import DocxTemplate


def read_row_value_to_dict(row, column_names):
    current = {}
    for col in column_names:
        value = row[col]
        if pd.notna(value):
            current[col] = value
        else:
            current[col] = ""
    return current


def trim_all_names(names):
    out = []
    for name in names:
        out.append(name.strip())
    return out


def read_excel_sheet_values(file_name, sheet_name):
    df = pd.read_excel(file_name, sheet_name)
    out_list = []

    names = df.columns.tolist()
    # print(names)
    names = trim_all_names(names)
    for _, row in df.iterrows():
        one = read_row_value_to_dict(row, names)
        out_list.append(one)

    return out_list


def read_excel_values(file_name, user_sheet_name):
    basedir = "transformed_doc"
    users = read_excel_sheet_values(file_name=file_name, sheet_name=user_sheet_name)

    for user in users:
        name = user['Name']
        image = user['Image']

        twi = image.split("、")
        if len(twi) == 1:
            os.rename(f"{basedir}/{twi[0]}", f"{basedir}/{name}.png")
        else:
            os.rename(f"{basedir}/{twi[0]}", f"{basedir}/{name}-N.png")
            os.rename(f"{basedir}/{twi[1]}", f"{basedir}/{name}-P.png")
        print(f'User - {name} - {image}')


if __name__ == "__main__":
    input_path = f"./users1.xlsx"

    read_excel_values(input_path, user_sheet_name="userImage")
