#########################################
# Code to remove miscellaneous clusters #
#########################################

import os
import csv

def clean_clusters(input_file, output_file, threshold):
    with open(input_file, 'r', newline='', encoding='utf8') as infile, \
         open(output_file, 'w', newline='', encoding='utf8') as outfile:

        # The part with the csv readers/writers has been adapted from chatGPT
        reader = csv.DictReader(infile, delimiter=',')
        fieldnames = reader.fieldnames
        writer = csv.DictWriter(outfile, fieldnames=fieldnames, delimiter=',')
        writer.writeheader()

        #Filter the lines based on the threshold
        for row in reader:
            try:
                #convert the percentages in floats to avoid errors
                percentage = float(row["Exact Match Percentage"].replace('%', '').strip())
                if percentage > threshold:#filter
                    writer.writerow(row)
            except ValueError:
                continue

def main():
    clusters_dir = "E:\SynologyDrive\SJSU\CS274\playlist recommender\data\playlist_continuation_data\csvs\clustering-no-split/analysis/200/clusters.csv"
    output_dir = "E:\SynologyDrive\SJSU\CS274\playlist recommender\data\playlist_continuation_data\csvs\clustering-no-split/clean/200/"
    os.makedirs(output_dir, exist_ok=True)
    output_file_2 = os.path.join(output_dir, f"clean.csv")
    clean_clusters(clusters_dir, output_file_2, threshold=2)

if __name__ == "__main__":
    main()

