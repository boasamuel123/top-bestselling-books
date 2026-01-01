#import pandas libary
import pandas as pd
#allows us to make a datafraem from bestseller csv file 
df = pd.read_csv("bestsellers.csv")

#exploring the data
#shows the first 5 rows in dataframe
print(df.head())
#shows the shape of the dataframe(how many rows and columns there are)
print(df.shape)
#shows the columns in the dataframe
print(df.columns)
#give a descrtion of the things that are in thr dataframe
print(df.describe())

#cleaning the data
#deletes duplicates 
df.drop_duplicates(inplace=True)

#renames columns to more optimal names
df.rename(columns={"Name":"Title", "Year": "Publication Year", "User Rating":"Rating"}, inplace=True)

#changes the data type of the price column
df["Price"] = df["Price"].astype(float)

#shows how many thhings there are in athour column 
author_counts = df["Author"].value_counts()
print(author_counts)

#shows avarage rating per genre
avg_rating_by_genre = df.groupby("Genre")["Rating"].mean()
print(avg_rating_by_genre)

#exports cleaned up data into a new csv file 
author_counts.head(10).to_csv("top_authors.csv")

#exports cleaned up data into a new csv file 
avg_rating_by_genre.to_csv("avg_rating_by_genre.csv")