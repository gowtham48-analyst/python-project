import pandas as pd
import matplotlib.pyplot as plt
#

# 1.dff-attendence
att=pd.read_csv("attendence.csv")

print(att)
dff=att.drop_duplicates(subset="Emp_ID")
print(dff)
print("_____________________________________________________")

# 1=count of employee id status:

status=dff.groupby("Status")["Emp_ID"].count()
print(status)
x=status.index
y=status.values

plt.subplot(2,2,1)
plt.bar(x,y)
plt.xlabel("status")
plt.ylabel("Emp_count")
plt.title("1.status count of employee")



# 2.d_r-salaries
sal=pd.read_csv("salaries.py.csv")
print(sal)
print("--------------------------------------------------------")
d_r=sal.drop_duplicates(subset="Emp_ID")
print(d_r)
print("-----------------------------------------------------------")

#2= performance rating of employee:

performance=d_r.groupby("Performance_Rating")[["Emp_ID","Net_Salary"]].count()
print(performance)

x=performance.index
y=performance.values

plt.subplot(2,2,2)
plt.plot(x,y)
plt.xlabel("performance")
plt.ylabel("count")
plt.title("2.performance rating")




# 3.s-employees
emp=pd.read_csv("employee.csv")
print(emp)
print("--------------------------------------------------------")
s=emp.drop_duplicates(subset="Emp_ID")
print(s)
print("_____________________________________________________")

# 3=count of employee by department:

department=s.groupby("Department")["Emp_ID"].count()
print(department)
x=department.index
y=department.values

plt.subplot(2,2,3)
plt.bar(x,y)
plt.xlabel("Department")
plt.ylabel("Number of employee")
plt.title("3.Department count of employee")
print("------------------------------------------------------")

# 4=count of employee by city:

city=s.groupby("City")["Emp_ID"].count()
print(city)
x=city.index
y=city.values

plt.subplot(2,2,4)
plt.bar(x,y)
plt.xlabel("city")
plt.ylabel("Number of employee")
plt.title("4.city count of employee")
plt.show()
print("---------------------------------------------------------")

# 5=count of employee by job title:

job_title=s.groupby("Job_Title")["Emp_ID"].count()
print(job_title)
x=job_title.index
y=job_title.values

plt.subplot(2,2,1)
plt.bar(x,y)
plt.xlabel("job title")
plt.ylabel("number of employee")
plt.title("5.job title count of employee")
print("----------------------------------------------------------------")

s["full_name"]=s["First_Name"]+" "+s["Last_Name"]
print(s)

#

# 4.dd-departments
dep=pd.read_csv("departments.csv")
print(dep)
print("--------------------------------------------------------")
dd=dep.drop_duplicates(subset="Dept_ID")
print(dd)
print("_____________________________________________________")

print(dd["Location"])
print("-----------------------------------------------------------")

# 6=budget allocation for each department:

budget=dd.groupby("Dept_ID")["Budget"].sum()
print(budget)
x=budget.index
y=budget.values

plt.subplot(2,2,2)
plt.plot(x,y)
plt.xlabel("Department")
plt.ylabel("budget")
plt.title("6.department budget")
print("----------------------------------------------------------------")

# 7=no of manager working in various location:

manager=dd.groupby("Location")["Manager_ID"].count()
print(manager)
x=manager.index
y=manager.values

plt.subplot(2,2,3)
plt.scatter(x,y)
plt.xlabel("location")
plt.ylabel("Number of manager")
plt.title("7.location count of manager")
print("_____________________________________________________")

# 1-joining of employee and salary:

dff1=pd.DataFrame(s)
dff2=pd.DataFrame(d_r)

dff3=pd.merge(dff1,dff2 , on="Emp_ID",how="inner")
print(dff3)
print("---------------------------------------------------------------------------------------------------")

# 8=net salary for each job_title:

net_salary=dff3.groupby("Job_Title")["Net_Salary"].max()
print(net_salary)
x=net_salary.index
y=net_salary.values

plt.subplot(2,2,4)
plt.bar(x,y)
plt.xlabel("job title")
plt.ylabel("salary")
plt.title("8.job title salary")
plt.show()
print("----------------------------------------------------------")

# 9=department wise deduction :

deduction=dff3.groupby("Department")["Deductions"].sum()
print(deduction)
x=deduction.index
y=deduction.values

plt.subplot(2,2,1)
plt.plot(x,y)
plt.xlabel("Department")
plt.ylabel("deductions")
plt.title("9.Deductions vs Department")

print("-------------------------------------------------------------------")

# 10=count of employee by department:

employee=dff3.groupby("Department")["Emp_ID"].count()
print(employee)
x=employee.index
y=employee.values

plt.subplot(2,2,2)
plt.bar(x,y)
plt.xlabel("department")
plt.ylabel("Number of employee")
plt.title("10.department count of employee")

print("_______________________________________________________")

# 11=avg salary of each department:

average=dff3.groupby("Department")["Net_Salary"].mean()
print(average)
x=average.index
y=average.values

plt.subplot(2,2,3)
plt.plot(x,y)
plt.xlabel("Department")
plt.ylabel("Net Salary")
plt.title("11.net salary average")

# print("---------------------------------------------------------------")


# 2-joining of department and employee:


mff1=pd.DataFrame(s)
mff2=pd.DataFrame(dd)

mff3=pd.merge(mff1,mff2, on="Dept_ID", how="inner")
print(mff3)
print("-------------------------------------------------------------------")

# 12=location wise count of employee:

location=mff3.groupby("Location")["Emp_ID"].count()
print(location)
x=location.index
y=location.values

plt.subplot(2,2,4)
plt.bar(x,y)
plt.xlabel("location")
plt.ylabel("No of employees")
plt.title("12.location count of employee")
plt.show()

print("-----------------------------------------------------------")

# 13=no of employee working under manager:

under_manager=mff3.groupby("Manager_ID")["Emp_ID"].count()
print(under_manager)
x=under_manager.index
y=under_manager.values

plt.subplot(2,2,1)
plt.scatter(x,y)
plt.xlabel("manager")
plt.ylabel("no of employees")
plt.title("13.employee under manager")

print("--------------------------------------------------------------")
#
#14=budget allocation for each job_title:

allocation=mff3.groupby("Job_Title")["Budget"].sum()
print(allocation)
x=allocation.index
y=allocation.values

plt.subplot(2,2,2)
plt.plot(x,y)
plt.xlabel("job_title")
plt.ylabel("total budget")
plt.title("14.job title budget")

print("--------------------------------------------------------------------")

# 3-joining of employee and attendence:

ss1=pd.DataFrame(dff)
ss2=pd.DataFrame(s)

ss3=pd.merge(ss1,ss2,on="Emp_ID",how="inner")
print(ss3)
print("-----------------------------------------------------------------")

# 15=no of employee hire in a date:

lk=ss3.groupby("Date")["Hire_Date"].count()
hire=lk.sort_values(ascending=False).head(10)
print(hire)
x=hire.index
y=hire.values

plt.subplot(2,2,3)
plt.scatter(x,y)
plt.xlabel("Date")
plt.ylabel("Hire")
plt.title("15. no of employee hire")
plt.show()