def main():
    print(split_rec('lMiED)teD5E,_hLAe;Nm,0@Dli&Eg ,#4aI?rN@T§&e7#4E #<(S0A?<)NT8<0'))


def extract_character(chracter):
    """Sorts a single character into one of two outputs"""
    out1, out2 = "", ""
    if 25>=90-ord(chracter) and 90-ord(chracter)>=0:
        # general case, upper case characters
        # converts the "chracter" to ascii and checks if the value is between the bounderies
        # does the entire english alphabet
        out2 += chracter
    elif chracter in (' ','|','Ö','Ä','Å'):
        # special case, upper case characters
        # These characters are harder to check with the ascii method, so another method to check for those
        out2 += chracter
    elif 25>=122-ord(chracter) and 122-ord(chracter)>=0:
        # general case, lower case characters
        # converts the "chracter" to ascii and checks if the value is between the bounderies
        # does the entire english alphabet
        out1 += chracter
    elif chracter in ('.','_','ö','ä','å'):
        # special case, lower case characters
        # These characters are harder to check with the ascii method, so another method to check for those
        out1 += chracter
    return  out1,out2 

def split_rec(input_string):
    """Sorts the input string through recursion"""
    first_output, second_output = "", ""
    
    if len(input_string)==0:
        return "" , ""

    first_output, second_output = extract_character(input_string[0]) # Extract first charcter in string

    first_rec_result, second_rec_result=split_rec(input_string[1:]) # Do recursion
    
    first_output += first_rec_result
    second_output += second_rec_result
    # Add the new character to the start ofthe output string
    return first_output, second_output 

def split_it(input_string):
    """Sorts the input string through iteration"""
    first_output, second_output = '', ''
    for each_charater in input_string:
        first_out, second_out = extract_character(each_charater)
        # Sort the return value from the function into one of the outputs
        first_output += first_out
        second_output += second_out
    return first_output,second_output

if __name__ == "__main__":
    main()
    