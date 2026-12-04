WOTS_HASH=0
WOTS_PK=1
TREE=2
FORS_TREE=3
FORS_ROOTS=4
WOTS_PRF=5
FORS_PRF=6

class ADRS:
    def __init__(self):
        self.adrs = bytearray(32)

    def setLayerAddress(self, l):
        self.adrs[0:4]=l.to_Byte(4,'big')

    def setTreeAddress(self,t):
        self.adrs[4:16]=t.to_Byte(12,'big')

    def setTypeAndClear(self,Y):
        self.adrs[16:20]=Y.to_Byte(4,'big')
        self.adrs[20:32]=bytes(12)

    def setKeyPairAddress(self,i):
        self.adrs[20:24]=i.to_Byte(4,'big')

    def setChainAddress(self,i):
        self.adrs[24:28]=i.to_Byte(4,'big')

    def setTreeHeight(self,i):
        self.adrs[24:28]=i.to_Byte(4,'big')

    def setHashAddress(self,i):
        self.adrs[28:32]=i.to_Byte(4,'big')

    def getKeyPairAddress(self):
        return int.from_bytes(self.adrs[20:24], 'big')
        
    def getTreeIndex(self):
        return int.from_bytes(self.adrs[28:32], 'big')
        
        

adrs = ADRS()

adrs.setTypeAndClear(WOTS_PK)