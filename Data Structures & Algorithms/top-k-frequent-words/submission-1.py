class Solution:
    def topKFrequent(self, words: List[str], k: int) -> List[str]:
        char_count={}
        for word in words:
            char_count[word]=char_count.get(word,0)+1
        arr,res=[],[]
        for word,count in char_count.items():
            arr.append([word,count])
        arr.sort(key=lambda x:(-x[1],x[0]))
        for i in range(k):
            res.append(arr[i][0])
        return res
        
