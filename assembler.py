mnemonic_A:dict = {
                            "NOP" :'0000',
                            "MOV" :'0001',
                            "ADD" :'0010',
                            "SUB" :'0011',
                            "AND" :'0100',
                            "OR"  :'0101',
                            "RLC" :'0110',
                            "RRC" :'0110',
                            "SETC":'0110',
                            "CLRC":'0110',
                            "PUSH":'0111',
                            "POP" :'0111',
                            "OUT" :'0111',
                            "IN"  :'0111',
                            "NOT" :'1000',
                            "NEG" :'1000',
                            "INC" :'1000',
                            "DEC" :'1000',    
                        }

mnemonic_B:dict = {
                            "JZ"  :'1001',
                            "JN"  :'1001',
                            "JC"  :'1001',
                            "JV"  :'1001',
                            "LOOP":'1010',
                            "JMP" :'1011',
                            "CALL":'1011',
                            "RET" :'1011',
                            "RTI" :'1011'       
                        }

mnemonic_L:dict = {
                            "LDM":'1100',
                            "LDD":'1100',
                            "STD":'1100',
                            "LDI":'1101',
                            "STI":'1110'
}
lookup_L:dict =   {
                            "LDM":"r0",
                            "LDD":"r1",
                            "STD":"r2"    
}

registers:dict = {
                            "r0" :'00',
                            "r1" :'01',
                            "r2" :'10',
                            'r3' :'11'
}       

def convert_to_bin(line:list,dictionary:dict):
            
            assembled_string = dictionary[line[0]]+registers[line[1]]+registers[line[2]]#concatenate the strings
            converted = int(assembled_string,2) #convert them to a binary number
            byte = converted.to_bytes(1,byteorder = "big") #convert to be casted into a byte with big endian
            return byte



#start of the main code
file_path_read  = input("Please input the path to the assembly file\n")
f_read = open(file_path_read,'r')
lines: list = []
lines = f_read.readlines()
num_lines = len(lines)
lines_to_write:list = []


for i in range(0,num_lines):
    #check the type of instruction
    if lines[i].split()[0] in mnemonic_A.keys():
        if lines[i].split()[0] == "NOP":
            inst_byte = convert_to_bin(["NOP","r0","r0"],mnemonic_A)
            lines_to_write.append(inst_byte)
            
            
        elif lines[i].split()[0] in ['RLC','PUSH','NOT']:
            word1,word2 = lines[i].split()
            inst_byte = convert_to_bin([word1,"r0",word2],mnemonic_A)
            lines_to_write.append(inst_byte)
            
        elif lines[i].split()[0] in ['RRC','POP','NEG']:
            word1,word2 = lines[i].split()
            inst_byte = convert_to_bin([word1,"r1",word2],mnemonic_A)
            lines_to_write.append(inst_byte)
            
        elif lines[i].split()[0] in ['SETC','OUT','INC']:
            word1 = lines[i].split()[0]
            if word1 == 'SETC':
                inst_byte = convert_to_bin([word1,"r2","r0"],mnemonic_A)
                lines_to_write.append(inst_byte)
            else:
                word2 = lines[i].split()[1]
                inst_byte = convert_to_bin([word1,"r2",word2],mnemonic_A)
                lines_to_write.append(inst_byte)
            
        elif lines[i].split()[0] in ['CLRC','IN','DEC']:
            word1 = lines[i].split()[0]
            if word1 == "CLRC":
                inst_byte = convert_to_bin([word1,"r3","r0"],mnemonic_A)
                lines_to_write.append(inst_byte)
            else:
                word2 = lines[i].split()[1]
                inst_byte = convert_to_bin([word1,"r3",word2],mnemonic_A)
                lines_to_write.append(inst_byte)    
        
        else:
            word1,word2,word3 = lines[i].split()
            inst_byte = convert_to_bin([word1,word2,word3],mnemonic_A)
            lines_to_write.append(inst_byte)
            
            
    elif lines[i].split()[0] in mnemonic_B.keys():
        if lines[i].split()[0] in ['JZ','JMP']:
            word1,word2 = lines[i].split()
            inst_byte = convert_to_bin([word1,"r0",word2],mnemonic_B)
            lines_to_write.append(inst_byte)
            
        elif lines[i].split()[0] in ['JN','CALL']:
            word1,word2 = lines[i].split()
            inst_byte = convert_to_bin([word1,"r1",word2],mnemonic_B)
            lines_to_write.append(inst_byte)
            
        elif lines[i].split()[0] in ['JC','RET']:
            word1 = lines[i].split()[0]
            if word1 == "RET":
                inst_byte = convert_to_bin([word1,"r2","r0"],mnemonic_B)
                lines_to_write.append(inst_byte)
            else:
                word2 = lines[i].split()[1]
                inst_byte = convert_to_bin([word1,"r2",word2],mnemonic_B)
                lines_to_write.append(inst_byte)
            
        elif lines[i].split()[0] in ['JV','RTI']:
            word1 = lines[i].split()[0]
            if word1 == "RTI":
                inst_byte = convert_to_bin([word1,"r3","r0"],mnemonic_B)
                lines_to_write.append(inst_byte)
            else:
                word2 = lines[i].split()[1]
                inst_byte = convert_to_bin([word1,"r3",word2],mnemonic_B)
                lines_to_write.append(inst_byte)
        else:
            word1,word2,word3 = lines[i].split()
            inst_byte = convert_to_bin([word1,word2,word3],mnemonic_B)
            lines_to_write.append(inst_byte)
            
            
    elif lines[i].split()[0] in mnemonic_L.keys():
        if lines[i].split()[0] in ["LDM","LDD","STD"]:#the operation will be done twice
            word1,word2,num = lines[i].split()
            inst_byte = convert_to_bin([word1,lookup_L[word1],word2],mnemonic_L)
            lines_to_write.append(inst_byte)
            
            converted = int(num)
            inst_byte = converted.to_bytes(1,byteorder = "big")
            lines_to_write.append(inst_byte)
        else:
            word1,word2,word3 = lines[i].split()
            inst_byte = convert_to_bin([word1,word2,word3],mnemonic_L)
            lines_to_write.append(inst_byte)
    else:
        raise Exception("not a part of the ISA")    


f_read.close()        


file_path_write = input("Please input the path to the binary file, or create a new one if it doesn't exist already\n")
f_write = open(file_path_write,"wb") 

for byte in lines_to_write:
    f_write.write(byte)

f_write.close()
