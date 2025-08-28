def main():
    while True:
        pass

def interpret(expression,values):
    """interprets an expression and returns if the expression is true or false"""
    if type(expression) == str:
        return only_string_case(expression,values)
        
    elif expression[1] == 'OR' and len(expression)==3:
        return OR_case(expression,values)

    elif expression[1] == 'AND' and len(expression)==3:
        return AND_case(expression,values)
       
    elif expression[0] == "NOT" and len(expression)==2: 
        return NOT_case(expression,values)
     
def check_if_value_is_key_in_dict(current,values):
    """Checks if the str "current" is a key in the dict "Values" """
    return current in values

def AND_case(expression,values):
    """Handles cases where AND is used in the expression"""
    if interpret(expression[0],values) == interpret(expression[2],values) == 'true':
        return 'true'
    else:
        return 'false'

def NOT_case(expression,values):
    """Handles cases where NOT is used in the expression"""
    if interpret(expression[1],values) == 'true':
        return 'false'
    else:
        return 'true' 

def OR_case(expression,values):
    """Handles cases where OR is used in the expression"""
    if interpret(expression[0],values) == interpret(expression[2],values) == 'false':
        return 'false'
    else:
        return 'true'

def only_string_case(expression,values):
    """Handles cases where the expression is a string"""
    if check_if_value_is_key_in_dict(expression,values):    
        return values[expression]
    else:
        return expression

if __name__ == "__main__":
    main()