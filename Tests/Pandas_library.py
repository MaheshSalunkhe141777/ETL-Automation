import pandas as pd


dict = {

    "EID" :[ 101,101,102,103,104],
    "Ename" : ["Mahesh","Mahesh","ABC","EFG","HIJ"],
    "Salary" : [10000,10000,20000,30000,40000],
    "Edpt" : ["QA","QA","DEV","QA","DEV"]

    }
orders = {
    "Order_id" : [1,2,3,4],
    "product_mname" : ["Laptop","TV","Phone","Mouse"],
    "EID"  : [ 101,102,103,104]

      }


######## Part1 read unstrucrte data
df = pd.DataFrame(dict)
df1 = pd.DataFrame(orders)
# print(df)
# print(df.head(2))
# print(df.tail(2))
# print(df.to_string()) # display all the rows from dataframe
########## Paart 2 JOINS#################
# print(pd.merge(left=df,right=df1,on="EID",how='inner'))


##########Part 3 Agregate function#####

# print(df["Salary"].sum())
# print(df["Salary"].count())
# print(df["Salary"].min())
# print(df["Salary"].max())
# print(df["Salary"].mean())
#
#
# print(df["Salary"].agg(["count","min","max","sum","mean"]))

# print(df.groupby("Edpt")["Salary"].sum())
# print(df.groupby("Edpt")["Salary"].agg(["count","min","max","sum","mean"]))

##Find dupliacted values
# print(df[df.duplicated(subset="EID",keep=False)])
# print(df.groupby('EID').size().reset_index(name='count').query('count > 1'))


