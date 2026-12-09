class MyHashSet:

    def __init__(self):
        # self.myhashset= []
        self.myhashset = [False] * 1000001

    def add(self, key: int) -> None:
        # if key not in self.myhashset:
        #     self.myhashset.append(key)
        self.myhashset[key] = True

    def remove(self, key: int) -> None:
        # if key in self.myhashset:
        #     self.myhashset.remove(key)
        self.myhashset[key] = False

    def contains(self, key: int) -> bool:
        # if key in self.myhashset:
        #     return True
        # else:
        #     return False
        return self.myhashset[key]

# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)