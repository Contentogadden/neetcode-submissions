class Solution {
    public int[] getConcatenation(int[] nums) {
        int[] some = new int[nums.length * 2];
        int count = 0;
        
        for (int i = 0; i < nums.length; i++) {
            some[i] = nums[i];
            count++;
        
        }
        for (int j = 0; j < nums.length; j++) {
            some[count++] = nums[j];
        }
        return some;
    }
}