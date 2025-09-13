def tamanho_ultimo(number): 
    return len(str(bin(number)[2:]))
    
def print_formatted(number):
    results = []
    k = tamanho_ultimo(number)
    for i in range(1, number+1):
        decimal = i
        octal = oct(i)[2:]
        hexadecimal = hex(i)[2:].upper()
        binario = bin(i)[2:]
        results.append((str(decimal), str(octal), str(hexadecimal), str(binario)))
        
    for result in results:
        print(("{:>"+ str(k) + "} {:>"+ str(k) + "} {:>"+ str(k) + "} {:>"+ str(k) + "}").format(*result))
            
    return results
    
    

if __name__ == '__main__':
    n = 63
    print_formatted(n)