import sys
from models import Asset
from helpers import validate_asset,duplicate,load_assets

assets=[]
existing_ids=[]
n=0
count=0
count1=0
try:     
    existing_ids=load_assets("asset_register.txt")

except FileNotFoundError:
     print("No existing register found. A new register will be created.")

try:
    n=int(input("Enter no.of assets:"))

except ValueError:
    print("Enter the input in numeric values")
    sys.exit()
if n>0:

    for i in range(n):
        asset_id=input("Enter the asset ID:").strip()
        asset_name =input("Enter the Asset Name:").strip()
        category = input("Enter the Category:").strip()
        status = input("Enter the Status:").strip()

        if  validate_asset(asset_id,asset_name,category,status):

            asset =Asset(asset_id,asset_name,category,status)
        
            if not duplicate(asset_id,assets) and asset_id not in existing_ids:
                
                    assets.append(asset)
                    count+=1
                
            else:
                print("Duplicate asset ID is found")
                count1+=1
                continue
        else:
            
            count1+=1
            print("Error Occured....")
            continue
else:
    print("Enter a positive number:")
    sys.exit()
with open("asset_register.txt","a",encoding="utf-8") as file:
    for asset1 in assets:
        file.write(f"{asset1.asset_id}  ,  {asset1.name}  ,  {asset1.category}  ,  {asset1.status}\n")
print("succesfully registered: ",count," Rejected: ",count1)



    




        


