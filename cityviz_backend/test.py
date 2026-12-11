import os, json
import numpy as np

file_dir = r"C:\Users\akiha\Desktop\src_data\0314"
for file_name in os.listdir(r"C:\Users\akiha\Desktop\src_data\0314"):
    with open(os.path.join(file_dir, file_name), "r", encoding="utf-8") as f:
        file_data = [line.split(",")[1:] for line in list(f.readlines())[1:]]

        for line in file_data:
            for data_idx, data in enumerate(line):
                line[data_idx] = float(data)

    np.savetxt(os.path.join(file_dir, file_name.replace(".csv", ".txt")), file_data)
