import re
import pandas as pd
from datetime import datetime

def is_integer(attr):
    try:
        int(attr)
        return True
    except ValueError:
        return False

def is_alphanumeric(attr):
    return bool(re.match("^[.a-zA-Z0-9]*$", attr))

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
        if((len(lhs)==1) and (lhs[0] in Key)):
            if(tables.get(lhs[0])==None):
                tables[lhs[0]] = []
                tables[lhs[0]].extend(lhs + rhs)
            else:
                tables[lhs[0]].extend(rhs)  
            if(tables.get('Candidate')==None):
                tables["Candidate"] = []
                tables["Candidate"].extend(Key + lhs)
            else:
                tables["Candidate"].extend(lhs)
        if((len(lhs)==1) and (lhs[0] not in Key)):
            if(tables.get('Candidate')==None):
                tables["Candidate"] = []
                tables["Candidate"].extend(Key + lhs + rhs)
            else:
                tables["Candidate"].extend(lhs + rhs)
        if(len(lhs)>1):
            if(tables.get('Candidate')==None):
                tables["Candidate"] = []
                tables["Candidate"].extend(Key + lhs)
                tables["Candidate"].extend(rhs)
            else:
                tables["Candidate"].extend(lhs + rhs)
    check_key = 0
    for table, attributes in tables.items():
        tables[table] = list(set(attributes))
        if(set(sorted(Key)).issubset(set(sorted(attributes)))):
            check_key = 1
    if(check_key == 0):
        tables["Candidate"] = Key
    return tables

def convert_to_3NF(FD, Key, tables):
    new_tables = {}
    lhs_fd = []
    for fd in FD:
        lhs, rhs = fd.split('->')
        l = lhs.strip().split(',')
        for i in l:
            lhs_fd.append(i.strip())
    for tname,attr in tables.items():
        if(tname not in lhs_fd):
            for fd in FD:
                l,r = fd.split("->")
                lhs = l.strip().split(",")
                rhs = r.strip().split(",")
                if(len(lhs)==1):
                    if((set(lhs).issubset(set(attr))) and (set(rhs).issubset(set(attr))) and (not set(lhs).issubset(set(Key)))):
                        new_attr = attr
                        for i in rhs:
                            new_attr.remove(i)
                        if(new_tables.get(tname)==None):
                            new_tables[tname] = []
                            new_tables[tname].extend(new_attr)
                        else:
                            new_tables[tname].extend(new_attr) 
                        if(new_tables.get(lhs[0])==None):
                            new_tables[lhs[0]] = []
                            new_tables[lhs[0]].extend(lhs + rhs)
                        else:
                            new_tables[lhs[0]].extend(rhs)                        
        elif(tname in lhs_fd):
            new_tables[tname] = attr
    for table, attributes in new_tables.items():
        new_tables[table] = list(set(attributes))
    return new_tables                    

def convert_to_BCNF(FD, Key, tables):
    new_tables = {}
    count = 0
    #traversing through each functional dependency
    for fd in FD:
        lhs_fd = []
        rhs_fd = []
        lhs, rhs = fd.split('->')
        l = lhs.strip().split(',')
        for i in l:
            lhs_fd.append(i.strip())
        r = rhs.strip().split(',')
        for i in r:
            rhs_fd.append(i.strip())
        # if fd has only 1 attribute on left hand side
        if(len(lhs_fd) == 1):
            # if the table is already available in original table
            if(lhs_fd[0] in tables.keys()):
                # add the same table_name-attribute pair to the new table 
                new_tables[lhs_fd[0]] = tables.get(lhs_fd[0])
            # if the table is not available in original table
            else:
                # create a new table_name-attribute pair and add to the new table
                new_tables[lhs_fd[0]] = []
                new_tables[lhs_fd[0]].extend(rhs_fd)
        elif(len(lhs_fd)>1):
            # if left hand side of the functional dependency is equvivalent to key
            if(sorted(lhs_fd) == sorted(Key)):
                # Add the rhs to the "Candidate" table
                if(new_tables.get('Candidate') == None):
                    new_tables["Candidate"] = []
                    new_tables["Candidate"].extend(Key + rhs_fd)
                else:
                    new_tables["Candidate"].extend(rhs_fd)
            # if left hand side of the functional dependency is not equvivalent to key
            else:
                # Add the lhs to the "Candidate" table so that the relation between new decomposed table and candidate table exists
                if(new_tables.get('Candidate') == None):
                    new_tables["Candidate"] = []
                    new_tables["Candidate"].extend(Key + lhs_fd)
                else:
                    new_tables["Candidate"].extend(lhs_fd)
                # Create a new table-attribute pair denoting a decomposition
                new_tables[count] = []
                new_tables[count].extend(lhs_fd + rhs_fd)
            count += 1
    # travering through each table-attribute pair, to get only distinct attribute pairs in the table
    for table, attributes in new_tables.items():
        c = set()
        for i in attributes:
            c.add(i)
        new_tables[table] = list(c)
    # returning the new resultant table
    return new_tables
           
def convert_to_4NF(FD, Key, MVD, tables):
    # highest integer value in keys in given tables dictionary
    # to get the next integer value for a table name in new tables
    highest_int = 0
    for key in tables.keys():
        if(isinstance(key, int)):
            if(key>highest_int):
                highest_int = key
    new_tables = {}
    mvds = {}
    #traversing through each MVD
    for mvd in MVD:
        # splitting each mvd of MVD to lhs and rhs
        lhs,rhs = mvd.split('->>')
        l = lhs.strip().split(',')
        lhs = []
        for i in l:
            lhs.append(i.strip())
        r = rhs.strip().split(',')
        rhs = []
        for i in r:
            rhs.append(i.strip())
        # Appending all MVDs to mvds dictionary
        if(lhs in mvds.keys()):
            mvds[lhs].extend(rhs)
        else:
            mvds[lhs] = []
            mvds[lhs].extend(lhs+rhs)
    # traversing through each value of MVD dictionary
    for items in mvds.values():
        flag = 0
        # traversing through each relation of tables dictionary
        for attr in tables.values():
            # if the mvd exists in attr that is X->A and X->B if there is a relation (X,A,B) then the MVD is invalid
            if(set(items).issubset(set(attr))):
                flag = 1
        if(flag == 0):
            # if the mvd doesn't exists in attr that is X->A and X->B if there is no relation (X,A,B) then the MVD is valid
            # each MVD is decomposed to a new relation
            for i in range(1,len(items)):
                new_tables[highest_int] = []
                new_tables[highest_int].append(items[0])
                new_tables[highest_int].append(items[i]) 
                highest_int += 1
            if("Candidate" in tables.keys()):
                tables["Candidate"].append(items[0])
    # Merging both original and new dictionary
    merged_dict = {**tables, **new_tables}    

    # travering through each table-attribute pair, to get only distinct attribute pairs in the table
    for table, attributes in merged_dict.items():
        c = set()
        for i in attributes:
            c.add(i)
        merged_dict[table] = list(c)
        
    return merged_dict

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
        FDs.append(sorted(k))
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
        MVDs.append(sorted(list(set(attributes))))
    print(FDs)
    print(MVDs)
    for i in MVDs:
        f = 0
        for j in FDs:
            if(set(i).issubset(set(j))):
                f = 1
        if(f == 0):
            print(i)
            return False
    return True

FD = ['StudentID -> FirstName, LastName', 'Course -> CourseStart, CourseEnd', 'Course, Professor -> classRoom', 'Professor -> ProfessorEmail']
Key = ['StudentID', 'Course']
MVD = ['Course ->> Professor', 'Course ->> classRoom', 'StudentID ->> Course', 'StudentID ->> Professor']
# data_types = check_datatypes("Datasets\Sample1.csv")
# print(data_types)
tables = convert_to_2NF(FD,Key)
# for i,j in tables.items():
#     print(f'{i} -->> {j}')
# print("3NF function")
tables_3nf = convert_to_3NF(FD, Key, tables)
# print("3NF tables")
# for i,j in tables_3nf.items():
#     print(f'{i} -->> {j}')
print("BCNF tables")
tables_4nf = convert_to_BCNF(FD, Key, tables_3nf)

for i,j in tables_4nf.items():
    print(f'{i} -->> {j}')   
# print(check_4nf(FD, Key, MVD))
