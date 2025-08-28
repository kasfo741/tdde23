
def extract_letter(chracter):
    """Function sorting a character into an output string"""
    out1=[]
    out2=[]
    if 25>=90-ord(chracter)>0 and 90-ord(chracter)>0:
        # general case, upper case characters
        out2.append(chracter)
    elif chracter in (' ','|','Ö','Ä','Å'):
        # special case, upper case characters
        out2.append(chracter)
    elif 25>=122-ord(chracter) and 122-ord(chracter)>0:
        # general case, lower case characters
        out1.append(chracter)
    elif chracter in ('.','_','ö','ä','å'):
        # special case, lower case characters
        out1.append(chracter)
    return  "".join(out1), "".join(out2)

def split_rec(input_string):
    """Sorts the input string through recursion"""
    first_output = ""
    second_output = ""
    input_list=list(input_string) # Convert to list, since it's easier to to work with imo
    first_output, second_output = extract_letter(input_list[0])
    if len(input_list)==1:
        # Prevent infinite loops, make the recursion end
        return first_output, second_output
    input_list.pop(0)
    temp_first_output,temp_second_output=split_rec(input_list)
    return first_output+temp_first_output, second_output+temp_second_output

def split_it(input_string):
    """Sorts the input string through iteration"""
    first_output = ''
    second_output = ''
    for each_charater in input_string:
        first_out, second_out = extract_letter(each_charater)
        # Sort the return value from the function into one of the outputs
        first_output += first_out
        second_output += second_out
    return first_output,second_output
t,c=split_rec("'lMiED)teD5E,_hLAe;Nm,0@Dli&Eg ,#4aI?rN@T§&e7#4E #<(S0A?<)NT8<0'")
