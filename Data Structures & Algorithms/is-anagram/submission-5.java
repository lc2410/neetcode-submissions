class Solution {
    public boolean isAnagram(String s, String t) {
        Map<Character, Integer> charSeen = new HashMap<>();
        for (char c: s.toCharArray()){
            charSeen.put(c,charSeen.getOrDefault(c,0)+1);
        }
        //System.out.println(charSeen);
        for (char c: t.toCharArray()){
            if (!charSeen.containsKey(c)){
                return false;
            }
            int newValue = charSeen.remove(c) - 1;
            if (newValue < 0){
                return false;
            }else if(newValue > 0){
                charSeen.put(c,newValue);
            }
        }
        return charSeen.size() == 0;
    }
}
