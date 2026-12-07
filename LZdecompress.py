import time

compressedFilename = "compressed.lz"
bit_binary = 16
final_filename = "decompressed.txt"
def extractCompressedBits(compressedFilename):
    with open("compressed.lz", "rb") as compressed:
        data= compressed.read()
        bits = "".join(format(byte, "08b") for byte in data)
        print(len(bits))
        print(bits)
        return bits

def decompress(bits):
    string = bits[bit_binary:]
    dictionary = {}
    symbols =  ["0","1"]
    i=0
    final_code = ""
    total_bytes = len(string)/bit_binary
    print(total_bytes)
    print(len(string)/bit_binary)
    j=0

    while (j<total_bytes):
        # x= input("press enter")
        byte = string[i: i+bit_binary]    
        address = string[i:i+(bit_binary-1)]
        # print(byte)
        # print(address)
        decoded = symbols[int(address, 2)-1] + string[i+(bit_binary-1)]
        # print(decoded)


        if decoded not in symbols:
            symbols.append(decoded)
            dictionary[byte] = decoded

        else:
            # print("done")
            final_code += decoded
            i += bit_binary
            j += 1
            if len(symbols) == 2**(bit_binary-1):
                dictionary= {}
                symbols = ["0", "1"]


    if bits[0:bit_binary] == bit_binary*"1":
        final_code += "1"
    elif bits[0:bit_binary] == bit_binary*"0":
        final_code += "0"


    print(final_code)
    # print(symbols)
    print(len(final_code))
    print(len(symbols))
    print(dictionary)
    print (symbols)

    return final_code

def writeToFile(bitsToBeWritten):
    with open("decompresed.txt", "wb") as decompressed:
        lenght_bytes = len(bitsToBeWritten)//8
        decompressed.write(int(bitsToBeWritten,2).to_bytes(lenght_bytes, byteorder="big"))
    decompressed.close()

start = time.perf_counter()

raw = extractCompressedBits(compressedFilename=compressedFilename)
bits = decompress(raw)
writeToFile(bitsToBeWritten=bits) 

end = time.perf_counter()

print(f"The time taken is {end - start:.04f} seconds")