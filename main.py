import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv("student_data.csv")
print(df.isnull())
df["Average"]=(df["Math"]+df["Science"]+df["English"])/3
top_student=df.sort_values(by="Average",ascending=False).head(3)
low_student=df.sort_values(by="Average").head(3)
above_student=df[df["Average"]>80]
df.to_csv("cleaned_student_data.csv")

plt.figure(figsize=(8,7))

plt.subplot(2,2,1)
plt.title("Average Marks",family="Arial",fontweight="bold",color="r")
plt.xlabel("Student Name",fontweight="bold",family="Arial")
plt.ylabel("Average Marks",fontweight="bold",family="Arial")
plt.bar(df["Name"],df["Average"],color="r")

plt.subplot(2,2,2)
plt.title("Average Marks",family="Arial",fontweight="bold",color="b")
plt.xlabel("Student Name",fontweight="bold",family="Arial")
plt.ylabel("Average Marks",fontweight="bold",family="Arial")
plt.plot(df["Name"],df["Average"],marker="o",mfc="white",mec="black")

plt.subplot(2,2,3)
plt.title("Average Marks Per Age",family="Arial",fontweight="bold",color="g")
plt.xlabel("Student Age",fontweight="bold",family="Arial")
plt.ylabel("Average Marks",fontweight="bold",family="Arial")
plt.scatter(df["Age"],df["Average"])

plt.subplot(2,2,4)
plt.title("Average Marks Histogram",family="Arial",fontweight="bold",color="hotpink")
plt.xlabel("Average Marks",fontweight="bold",family="Arial")
plt.hist(df["Average"])

plt.tight_layout()
plt.savefig("student_data.png")
plt.show()