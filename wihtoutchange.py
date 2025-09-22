import re
import pandas as pd

def is_integer(attr):
    try:
        int(attr)
        return True
    except ValueError:
        return False

def is_alphanumeric(attr):
    return bool(re.match("^[a-zA-Z0-9]*$", attr))

def is_alphanumeric(attr):
    pattern = r'^(?=.*[a-zA-Z0-9])(?=.*[.,/;-])'
    if re.search(pattern, attr):
        # Attribute of a VARCHAR type
        return True 
    else:
        # Attribute is NOT a VARCHAR type
        return False 
        
def is_date(value):
    try:
        pd.to_datetime(value)
        return True
    except ValueError:
        return False

def is_email(attr):
    email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,4}$'
    return re.match(email_pattern, attr)

def check_datatypes(csv_filePath):
    import csv
    with open(f'{csv_filePath}', mode ='r')as file:
        csvFile = csv.reader(file)
        header = next(csvFile)
        row1 = next(csvFile)
        data_types = {}
        for i,j in zip(header, row1):
            if(is_integer(j)):
                data_types[i] = "INT"
            elif(is_alphanumeric(j)):
                data_types[i] = "VARCHAR(100)"
            elif(is_date(j)):
                data_types[i] = "DATE"
            elif(is_email(j)):
                data_types[i] = "VARCHAR(50)"
    return data_types

def check_1NF(csv_filePath):
    import csv
    with open(f'{csv_filePath}', mode ='r')as file:
        csvFile = csv.reader(file)
        res=[]
        for row in csvFile:
            for i in row:
                res.append(i.split(","))
        for i in res:
            x = str(i)
            if("," in x[2:-2]):
                return False
    return True

def convert_1NF(csv_filePath):  
    import csv
    with open(f'{csv_filePath}', mode ='r')as file:
        csvFile = csv.reader(file)
        res = []
        res.append(next(csvFile))
        c = 0
        for row in csvFile:
            x = row
            each_index = [item.split(',') for item in x]
            num_elements = [len(sublist) for sublist in each_index]
            total_combinations = 1
            for num in num_elements:
                total_combinations *= num
            for i in range(total_combinations):
                new_item = []
                for j in range(len(each_index)):
                    element_index = i % num_elements[j]
                    new_item.append(each_index[j][element_index])
                    i //= num_elements[j]
                res.append(new_item)
        return res

def check_2NF(FD,Key):
    if(check_1NF(csv_filePath)):
        for i in FD:
            F = i.split("->")
            if(F[0] not in Key):
                continue
            if("," in F[0]):
                inter = F[0].split(",")
                if(sorted(inter) != sorted(Key)):
                    return False
            else:
                if(sorted(F[0]) != sorted(Key)):
                    return False
        return True


def convert_to_2NF(FD, Key):
    tables = {}
    res_table = {}

    for fd in FD:
        lhs, rhs = fd.split('->')
        l = lhs.strip().split(',')
        lhs = []
        for i in l:
            lhs.append(i.strip())
        r = rhs.strip().split(',')
        rhs = []
        for i in r:
            rhs.append(i.strip())
        if(sorted(lhs)==sorted(Key)):
            if(tables.get('Candidate')==None):
                tables["Candidate"] = lhs
                tables["Candidate"].extend(rhs)
            else:
                tables["Candidate"].extend(rhs)
        if(len(lhs)==1):
            if(tables.get(lhs[0])==None):
                tables[lhs[0]] = []
                tables[lhs[0]].extend(lhs + rhs)
            else:
                tables[lhs[0]].extend(rhs)  
            if(not set(lhs).issubset(set(Key))):
                if(tables.get('Candidate')==None):
                    tables["Candidate"] = Key
                    tables["Candidate"].extend(lhs)
                else:
                    tables["Candidate"].extend(lhs)
        if(len(lhs)>1):
            K=0
            for x in range(len(lhs)):
                if(K==1):
                    break
                i = lhs[x]
                if i in Key:
                    if(tables.get(i)==None):
                        tables[i] = []
                        tables[i].append(i)
                        tables[i].extend(rhs)
                    else:
                        tables[i].extend(rhs)
                    for j in range(0,x):
                        if(tables.get('Candidate')==None):
                            tables["Candidate"] = Key
                            tables["Candidate"].append(lhs[j])
                        else:
                            tables["Candidate"].append(lhs[j])
                    for j in range(x+1, len(lhs)):
                        if(tables.get('Candidate')==None):
                            tables["Candidate"] = Key
                            tables["Candidate"].append(lhs[j])
                        else:
                            tables["Candidate"].append(lhs[j])
                    K=1
    check_key = 0
    for table, attributes in tables.items():
        tables[table] = list(set(attributes))
        if(set(sorted(Key)).issubset(set(sorted(attributes)))):
            check_key = 1
    if(check_key == 0):
        tables["Candidate"] = Key
    return tables

def convert_to_2NF(FD, Key):
    tables = {}
    for fd in FD:
        lhs, rhs = fd.split('->')
        l = lhs.strip().split(',')
        lhs = []
        for i in l:
            lhs.append(i.strip())
        r = rhs.strip().split(',')
        rhs = []
        for i in r:
            rhs.append(i.strip())
        if(sorted(lhs)==sorted(Key)):
            if(tables.get('Candidate')==None):
                tables["Candidate"] = lhs
                tables["Candidate"].extend(rhs)
            else:
                tables["Candidate"].extend(rhs)
        if(len(lhs)==1):
            if(tables.get(lhs[0])==None):
                tables[lhs[0]] = []
                tables[lhs[0]].extend(lhs + rhs)
            else:
                tables[lhs[0]].extend(rhs)  
            if(not set(lhs).issubset(set(Key))):
                if(tables.get('Candidate')==None):
                    tables["Candidate"] = Key
                    tables["Candidate"].extend(lhs)
                else:
                    tables["Candidate"].extend(lhs)
        if(len(lhs)>1):
            K=0
            for x in range(len(lhs)):
                if(K==1):
                    break
                i = lhs[x]
                if i in Key:
                    if(tables.get(i)==None):
                        tables[i] = []
                        tables[i].append(i)
                        tables[i].extend(rhs)
                    else:
                        tables[i].extend(rhs)
                    for j in range(0,x):
                        if(tables.get('Candidate')==None):
                            tables["Candidate"] = Key
                            tables["Candidate"].append(lhs[j])
                        else:
                            tables["Candidate"].append(lhs[j])
                    for j in range(x+1, len(lhs)):
                        if(tables.get('Candidate')==None):
                            tables["Candidate"] = Key
                            tables["Candidate"].append(lhs[j])
                        else:
                            tables["Candidate"].append(lhs[j])
                    K=1
    check_key = 0
    for table, attributes in tables.items():
        tables[table] = list(set(attributes))
        if(set(sorted(Key)).issubset(set(sorted(attributes)))):
            check_key = 1
    if(check_key == 0):
        tables["Candidate"] = Key
    return tables



def check_3nf(FD, Key):
    c_key = ""
    for i in Key:
        c_key += i
    for i in FD:
        FD_l, FD_r = i.split("->")
        if("," in FD_l):
            FD_l_other = FD_l.split(",")
            if(set(sorted(FD_l_other)).issubset(set(sorted(Key)))):
                continue
        elif(set(sorted(FD_l)).issubset(set(sorted(Key)))):
            continue
        elif("," in FD_r):
            FD_r_other = FD_r.split(",")
            if(set(sorted(FD_r_other)).issubset(set(sorted(Key)))):
                continue
        elif(set(sorted(FD_r)).issubset(set(sorted(Key)))):
            continue
        else:
            for x in FD:
                FD_ll, FD_rr = x.split("->")
                if(FD_l in FD_rr) and (FD_ll in c_key):
                    return False
    return True  

def convert_to_3NF(FD, Key, tables):
    new_table = {}
    for tname,attr in tables.items():
        lhs = []
        rhs = []
        for fd in FD:
            lhs1,rhs1 = fd.split("->")
            l = lhs1.strip().split(',')
            for i in l:
                lhs.append(i.strip())
            r = rhs1.strip().split(',')
            for i in r:
                rhs.append(i.strip())
            if((set(lhs).issubset(set(attr))) and (set(rhs).issubset(set(attr)))):
                x = attr.copy()
                for i in rhs:
                    x.remove(i)
                p = lhs[0]
                if(new_table.get(p)==None):
                    new_table[p] = []
                    new_table[p].extend(x)
                else:
                    new_table[p].extend(x)
            else:
                if(new_table.get(tname)==None):
                    new_table[tname] = []
                    new_table[tname].extend(attr)
                else:
                    new_table[tname].extend(attr)
    for table, attributes in new_table.items():
        new_table[table] = list(set(attributes))
        if(set(sorted(Key)).issubset(set(sorted(attributes)))):
            check_key = 1
    if(check_key == 0):
        new_table["Candidate"] = Key    
    return new_table

def check_4nf(FD, Key, MVD):
    FDs = []
    MVDs = []
    for fd in FD:
        lhs,rhs = fd.split("->")
        l = lhs.strip().split(',')
        k = []
        for i in l:
            k.append(i.strip())
        r = rhs.strip().split(',')
        for i in r:
            k.append(i.strip())
        FDs.append(k)
    # print(FDs)
    mvd_dic = {}
    for mvd in MVD:
        lhs,rhs = mvd.split("->>")
        l = lhs.strip().split(',')
        kl = []
        for i in l:
            kl.append(i.strip())
        r = rhs.strip().split(',')
        kr = []
        for i in r:
            kr.append(i.strip())
        if(mvd_dic.get(kl[0])==None):
            mvd_dic[kl[0]] = []
            mvd_dic[kl[0]].extend(kl + kr)
        else:
            mvd_dic[kl[0]].extend(kr)
    for table, attributes in mvd_dic.items():
        MVDs.append(list(set(attributes)))
    for i in MVDs:
        if(set(i) not in FDs):
            return False
        # for j in FDs:
        #     c = 0
        #     print(f'FD - {j}')
        #     for column_name in i:
        #         print(f'attr -> {column_name}')
        #         if(column_name in j):
        #             c+=1
        #     print(f'c - {c}')
        #     if(c == len(i)):
        #         return False
    return True

def generate_sql_queries(FD, Key, tables, data_types):
    sql_statements = []
    fd_lhs = []
    fd_rhs = []

    for fd in FD:
        lhs, rhs = fd.split('->')
        x = lhs.strip().split(',')
        for i in x:
            if(i not in fd_lhs):
                fd_lhs.append(i)
        y = rhs.strip().split(',')
        for i in y:
            if(i not in fd_rhs):
                fd_rhs.append(y)

    for table_name, columns in tables.items():
        foreign_query = ""
        query = f'CREATE TABLE {table_name} ('
    
        count_of_keys = 0
        for x in columns:
            if x in fd_lhs:
                count_of_keys += 1

        for i in range(len(columns)):
            attr = columns[i]
            query += f'{attr} {data_types.get(attr)}'
            if(count_of_keys==1) and (attr in fd_lhs):
                query += " PRIMARY KEY"
            elif(attr == table_name):
                query += " PRIMARY KEY"
            elif(attr in fd_lhs):
                foreign_query += f', FOREIGN KEY {attr} REFERENCES {attr}({attr})'
            if(i != (len(columns)-1)):
                query += ", "
        xl = ""
        if(table_name == "Candidate"):
            xl += f', PRIMARY KEY ('
            for z in range(len(Key)):
                xl += f'{Key[z]}'
                if(z<(len(Key)-1)):
                    xl += ","
            xl += ")"
        if(not xl == ""):
            query += xl
        if(not foreign_query == ""):
            query += foreign_query
        query += ");"
    
        sql_statements.append(query)
    
    return sql_statements

print("Enter the csv file path:")
csv_filePath = input()
data_types = check_datatypes("Datasets\Sample.csv")
print(data_types)
if check_1NF(csv_filePath):
    print("In 1NF")
else:
    print("Not in 1NF")
res_1NF = convert_1NF(csv_filePath)
for i in res_1NF:
    print(i)
FD = []
print("Enter Functional Dependencies:   Eg(A->B, A,B->C, A->B,C)")
print("Enter 'Done' if completed")
i = 1
while(i):
    x = str(input())
    if(x=="DONE" or x=="done" or x == "Done"):
        i=0
    else:
        FD.append(x)
MVD = []
print("Enter Multi Valued Dependencies:   Eg(A->>B, A->>C)")
print("Enter 'Done' if completed")
i = 1
while(i):
    x = str(input())
    if(x=="DONE" or x=="done" or x == "Done"):
        i=0
    else:
        MVD.append(x)
print("Enter Key:")
Key = input().split(",")
print(f'Given Functional Dependencies: \n{FD}')
print(f'Given Key: \n{Key}')
if(check_2NF(FD, Key)):
    print("In 2NF")
else:
    print("Not in 2NF")
new_tables = {}
# Convert to 2NF
new_tables = convert_to_2NF(FD, Key)
print(new_tables)
if(check_3nf(FD, Key)):
    print("In 3NF")
else:
    print("Not in 3NF")

SQL_queries = generate_sql_queries(FD, Key, new_tables, data_types)
for query in SQL_queries:
    print(query)
