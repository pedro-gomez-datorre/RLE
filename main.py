from RLE import RLE
from FileManager import FileManager


PATH = "Test.txt"
OUTPUT = "OUTPUT.txt"
OUTPUT_DECODED = "OUTPUT_DECODED.txt"


def main():
        rle = RLE(1)
        file_manager = FileManager()


        Data_to_Encode = file_manager.read_file(PATH)
        Encoded_Data = rle.RLE_Encode(Data_to_Encode)


        file_manager.write_file(OUTPUT, Encoded_Data)


        Decoded_Data = rle.RLE_Decode(Encoded_Data)


        file_manager.write_file_decode(OUTPUT_DECODED, Decoded_Data)


if __name__ == "__main__":
    main()