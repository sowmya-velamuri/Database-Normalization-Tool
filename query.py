# tables = {'Candidate': ['g', 'a', 'c'], 'a': ['b', 'a'], 'c': ['d', 'f', 'c'], 'f':['f','e']}
# FD = ['a,c->g', 'a->b', 'c->d,f', 'f->e']
# Key = ['a', 'c']
# data_types = {'a': 'INT', 'b': 'VARCHAR(50)', 'c': 'INT', 'd': 'VARCHAR(50)', 'e': 'VARCHAR(50)', 'f': 'INT', 'g': 'INT'}

# sql_statements = []
# fd_lhs = []
# fd_rhs = []

# for fd in FD:
#     lhs, rhs = fd.split('->')
#     x = lhs.strip().split(',')
#     for i in x:
#         if(i not in fd_lhs):
#             fd_lhs.append(i)
#     y = rhs.strip().split(',')
#     for i in y:
#         if(i not in fd_rhs):
#             fd_rhs.append(y)

# for table_name, columns in tables.items():
#     foreign_query = ""
#     query = f'CREATE TABLE {table_name} ('
    
#     count_of_keys = 0
#     for x in columns:
#         if x in fd_lhs:
#             count_of_keys += 1

#     for i in range(len(columns)):
#         c=0
#         attr = columns[i]
#         query += f'{attr} {data_types.get(attr)}'
#         if(count_of_keys==1) and (attr in fd_lhs):
#             query += " PRIMARY KEY"
#         elif((attr in fd_lhs) and (attr not in Key) and (count_of_keys>0)):
#             query += " PRIMARY KEY"
#             c = 1
#         if((attr in fd_lhs) and (c==0)):
#             foreign_query += f', FOREIGN KEY {attr} REFERENCES {attr}({attr})'
#         if(i != (len(columns)-1)):
#             query += ", "
        
#     query += foreign_query
#     query += ");"
    
#     sql_statements.append(query)
    

# # Print the SQL statements for table creation
# for sql_statement in sql_statements:
#     print(sql_statement)

s= "abcd"
print(s[:-1])






'''
##convert to 2nf different
def convert_to_2NF(FD, Key):
    tables = {}
    tables["Candidate"] = Key
    res_table = {}

    for fd in FD:
        lhs, rhs = fd.split('->')
        lhs = lhs.strip().split(',')
        rhs = rhs.strip().split(',')

        if(sorted(lhs)==sorted(Key)):
                tables["Candidate"].extend(rhs)
        
        if(set(sorted(lhs)).issubset(set(sorted(Key)))):
            if(len(lhs)==1):
                x = str(lhs[0])
                if(tables.get(x)==None):
                    tables[x] = rhs
                    tables[x].extend(lhs)
                else:
                    tables[x].extend(rhs)
        elif(lhs not in Key):
                tables["Candidate"].extend(rhs)
                tables["Candidate"].extend(lhs)

    
    check_key = 0
    for table, attributes in tables.items():
        if(set(sorted(Key)).issubset(set(sorted(attributes)))):
            check_key = 1
    if(check_key == 0):
        tables["C"] = Key     
    
    i = 1
    for table, attributes in tables.items():
        res_table[i] = attributes
        i+=1
    
    return res_table

'''

'''
##convert to 2nd diff

def convert_to_2NF(FD, Key):
    tables = {}
    res_table = {}

    for fd in FD:
        lhs, rhs = fd.split('->')
        lhs = lhs.strip().split(',')
        rhs = rhs.strip().split(',')

        if(sorted(lhs)==sorted(Key)):
            if(tables.get('Candidate')==None):
                tables["Candidate"] = rhs
                tables["Candidate"].extend(lhs)
            else:
                tables["Candidate"].extend(rhs)
        
        if(set(sorted(lhs)).issubset(set(sorted(Key)))):
            if(len(lhs)==1):
                x = str(lhs[0])
                if(tables.get(x)==None):
                    tables[x] = rhs
                    tables[x].extend(lhs)
                else:
                    tables[x].extend(rhs)
        elif(lhs not in Key):
            if(tables.get('Candidate')==None):
                tables["Candidate"] = rhs
                tables["Candidate"].extend(lhs)
                tables["Candidate"].extend(Key)
            else:
                tables["Candidate"].extend(rhs)
                tables["Candidate"].extend(lhs)
    
    check_key = 0
    for table, attributes in tables.items():
        if(set(sorted(Key)).issubset(set(sorted(attributes)))):
            check_key = 1
    if(check_key == 0):
        tables["C"] = Key     
    
    i = 1
    for table, attributes in tables.items():
        res_table[i] = attributes
        i+=1
    
    return res_table
'''