<?php
$host = "localhost";
$user = "root";
$password = "";
$database = "foodbite";
$conn = mysqli_connect($host,$user,$password,$database);
if($conn){
    echo"Database Connected to succesfully";
}else{
    echo"Connection failed";
}
?>
        