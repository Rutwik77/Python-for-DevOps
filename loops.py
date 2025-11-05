# list -> ds which can hold multiple values of multiple data types
# array -> ds which can hold multiple values of same data types

list_of_cloud = ["AWS", "Azure", "GCP", "IBM Cloud"]
# print(list_of_cloud)

list_of_cloud.append("Oracle Cloud")
# print(list_of_cloud)

list_of_cloud.insert(2, "Alibaba Cloud")
# print(list_of_cloud)

for cloud in list_of_cloud:
    print(" ")
    print(cloud)

