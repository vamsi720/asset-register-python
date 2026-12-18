class Asset:
    def __init__(self,asset_id,name,category,status):
        self.asset_id=asset_id
        self.name=name
        self.category=category
        self.status=status

    def display_details(self):
        print(self.asset_id)
        print(self.name)
        print(self.category)
        print(self.status)

    