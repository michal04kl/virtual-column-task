import pandas
import re

def add_virtual_column(df: pandas.DataFrame, role: str, new_column: str) -> pandas.DataFrame:
    # New column name validation
    if not re.fullmatch(r'[a-zA-Z_]+', new_column):
        return pandas.DataFrame([])
    
    # Validating column names in a DataFrame
    for col in df.columns:
        if not re.fullmatch(r'[a-zA-Z_]+', col):
            return pandas.DataFrame([])
    
    # Expression validation - only letters, underscores, spaces, and + - * operators allowed
    role_stripped = role.strip()
    if not re.fullmatch(r'[a-zA-Z_\s\+\-\*]+', role_stripped):
        return pandas.DataFrame([])
    
    # Parsing an expression: tokenization into columns and operators
    tokens = re.split(r'(\+|-|\*)', role_stripped.replace(' ', ''))
    tokens = [t.strip() for t in tokens if t.strip()]
    
    # Checking if tokens are valid column names or operators
    operators = {'+', '-', '*'}
    columns_in_role = []
    for i, token in enumerate(tokens):
        if i % 2 == 0:  # should be the name of the column
            if not re.fullmatch(r'[a-zA-Z_]+', token):
                return pandas.DataFrame([])
            if token not in df.columns:
                return pandas.DataFrame([])
            columns_in_role.append(token)
        else:  # there should be an operator
            if token not in operators:
                return pandas.DataFrame([])
    
    # Calculating the value of a new column
    result = df.copy()
    computed = df[tokens[0]].copy()
    
    for i in range(1, len(tokens), 2):
        op = tokens[i]
        next_col = tokens[i + 1]
        if op == '+':
            computed = computed + df[next_col]
        elif op == '-':
            computed = computed - df[next_col]
        elif op == '*':
            computed = computed * df[next_col]
    
    result[new_column] = computed
    return result