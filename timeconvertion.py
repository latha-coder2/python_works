Total_seconds = int(input("Enter the Total seconds"))

hour = int(Total_seconds / 3600)
minutes = int((Total_seconds % 3600) / 60)
seconds = int((Total_seconds % 3600) % 60)
print(f"{hour}Hours {minutes}minutes {seconds}seconds ")