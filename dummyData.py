import random
import json
import uuid

def dummyData():
    towns = ["London," "Manchestar","Birstol","Birmingham","Belfast","York","Richmond","Portsmouth","liverpool","Blackwall"]
    business_List = []

    for i in range(100):
        id = str(uuid.uuid4())
        name = "Biz" + str(i)
        town = random.choice(towns)
        rating = random.randint(1,5)
        business_List.append({
            "id":id,
            "name":name,
            "town":town,
            "rating":rating,
            "review":[]
        })
    return business_List

business = dummyData()

with open ("data.json", "w") as fout:
    json.dump(business,fout,indent=4)


