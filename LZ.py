import time

filename = "farhan.txt"
code_bits = 16
address_bits ="015b"
compressedFilename = "compressed.lz"

def extractsRawBits(filename):
    with open(filename, "rb") as file:
        data= file.read()
        bits = "".join(format(byte, "08b") for byte in data)
        print(bits)

    return bits
  
def lempelZivCompressor(string):
    bit_sequences = ["0", "1"]
    code_word = {}
    older_bit = ""
    indexBinary = ""
    final_code =""

    for bit in string:
        # print(bit)
        # print(older_bit)
        sequence = older_bit + bit
        # print(sequence)
        
        if sequence in bit_sequences:
            older_bit = sequence 
            index = bit_sequences.index(sequence)+1
            indexBinary = "".join(format(index, address_bits))

        else:
            bit_sequences.append(sequence)
            older_bit=""
            code_word[sequence] = str(indexBinary) + bit
            final_code += code_word[sequence]
            sequence = ""

            if len(bit_sequences) == 2**(code_bits-1):
                code_word ={}
                bit_sequences = ["0", "1"]
                print ("compressing...")

    if sequence == "1":
        # final_code += "1"
        final_code = (code_bits)*"1" + final_code
    elif sequence == "0":
        # final_code += "0"
        final_code = (code_bits)*"0" + final_code
    elif sequence == "":
        final_code = "10"*int(code_bits/2) + final_code
    else:
        final_code = "10"*int(code_bits/2) + final_code + code_word[sequence]

    # print(bit_sequences)
    print(final_code)
    # print(code_word)
    # print(bit_sequences)

    print(final_code[0:code_bits])
    print(len(final_code)//8)
    print(len(final_code)/8)
    print(f"length of compression bits is {len(final_code)}")
    print(f"length of bits before compression {len(string)}")

    return final_code

def writeToFile (targetFilename, bits):
    with open(targetFilename, "wb") as compressed:
        total_bytes = len(bits)//8
        compressed.write(int(bits, 2).to_bytes(total_bytes, byteorder="big"))
    compressed.close()

start = time.perf_counter()

raw = extractsRawBits(filename=filename)
newBits= lempelZivCompressor(raw)
writeToFile(targetFilename=compressedFilename, bits=newBits)

end = time.perf_counter()

print(f"The time taken to compress is {end - start:.04f} seconds")