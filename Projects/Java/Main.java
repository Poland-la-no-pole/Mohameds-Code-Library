public class Main {
    int x;
    public Main(int y){
        this.x = y;
    }
    public static void main(String[] agrs){
        var myObj = new Main(4);
        System.out.println(myObj.x);
    }
}
