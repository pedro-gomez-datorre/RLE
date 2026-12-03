class RLE:
    def __init__(self, minimun: int):
        self.minimun = minimun
 
 
    def RLE_Encode(self, data: str) -> list:
        if not data:
            return []

        out = []
        count = 1
   
        for i in range(1, len(data)):
            if data[i] == data[i-1]:
                count +=1
            else:
                if count > self.minimun:
                    out.append((data[i-1], count))
                else:
                    for _ in range(count):
                        out.append(data[i-1])
                count = 1
       
        if count > self.minimun:
            out.append((data[-1], count))
        else:
            for _ in range(count):
                out.append(data[-1])
   
        return out
   
    def RLE_Decode(self, data: list) -> str:
        out = []
   
        for item in data:
            if isinstance(item, tuple):
                char, count = item
                out.append(char*count)
            else:
                out.append(item)
           
        return "".join(out)
