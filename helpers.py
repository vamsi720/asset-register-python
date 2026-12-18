def validate_asset(asset_id,name,category,status):
    if  asset_id.strip() =="" or name.strip()=="" or category.strip()=="" or status.strip()=="":
        return False
    else:
        return True

def duplicate(asset_id,assets):
    for asset in assets:
        if asset.asset_id == asset_id:
          return True
        
    return False


def load_assets(file_name):
    asset_ids=[]
    with open(file_name,"r",encoding="utf-8")as file:
        records = file.readlines()
        
        for record in records:
            parts=record.split(",")
            asset_ids.append(parts[0].strip())

    
    

#return bool(asset_id.strip() and name.strip() and category.strip())

