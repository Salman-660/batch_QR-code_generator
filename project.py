import sys
import re
import csv
import qrcode
import os
import shutil


def main():
    data = cmd_input()
    allowed = [
        "black",
        "white",
        "red",
        "blue",
        "yellow",
        "orange",
        "purple",
        "pink",
        "cyan",
        "magenta",
        "gray",
    ]

    try:
        colours = input(
            "enter background and qr code colour you want, seperated by commas (in order): "
        ).split(",")
        colours = [c.strip().lower() for c in colours]
        if len(colours) == 2:
            colour_b, colour_f = colours
            if colour_b in allowed and colour_f in allowed:
                b, f = colour_b, colour_f
            else:
                b, f = "white", "black"
        else:
            raise ValueError
    except ValueError:
        print("no valid colours selected, defaults applied")
        b, f = "white", "black"

    try:
        box = int(input("Enter QR box size: "))
        border = int(input("Enter border size: "))
    except ValueError:
        print("default sizes applied")
        box, border = 10, 4

    if type(data) == str:
        print(f"QR code saved as {qr_generator(data, colour_f=f, colour_b=b, box=box, border=border)}")

    elif type(data) == list:
        for i, value in enumerate(data):
            l = qr_generator(value, f, b, "qr_" + str(i) + ".jpg", box, border)
            print(f"Saved {l}")
        name = input("Enter your folder name: ")
        export(name)


def cmd_input():
    if len(sys.argv) == 1:
        instructions = f""" options: 
        1) batch qr code genertion (-b)
        2) single qr code generation (-s)
        run your program again and structure your command as follows
        for batch generation, python {sys.argv[0]} -b<csv_column_no> csv_file
        note: in place of <csv_column_no>, add column no of your csv file 
               that you want to generate into QR codes 
        for single generation, python {sys.argv[0]} -s"""
        sys.exit(instructions)

    match = re.fullmatch(r"-b(\d+)", sys.argv[1])
    if len(sys.argv) >= 2:
        if (sys.argv[1]).lower() == "-s":
            data = single_input()
            return data
        elif match:
            data = csv_input(sys.argv[2], match.group(1))
            return data
        else:
            sys.exit("invalid flag, -b<no> and -s accepted only")
    else:
        sys.exit("invalid command, please structure command as defined")


def csv_input(file_name, column_no):
    try:
        with open(file_name) as csvfile:
            data = list()
            reader = csv.reader(csvfile)
            for row in reader:
                data.append(row[(int(column_no) - 2)])
            return data

    except FileNotFoundError:
        sys.exit("csv file does not exist")


def single_input():
    data = input("enter any text or link to generate into QR code: ")
    return data


def qr_generator(data, colour_f, colour_b, name="qrcode.png", box=10, border=4):
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=box,
        border=border,
    )
    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color=colour_f, back_color=colour_b)
    img.save(name)
    return name


def export(folder="QR_dir"):
    os.makedirs(folder, exist_ok=True)
    for file in os.listdir("."):
        if file.endswith(".jpg"):
            shutil.move(file, os.path.join(folder, file))


if __name__ == "__main__":
    main()
