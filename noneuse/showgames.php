<?php
$servername = "localhost";
$username = "root";  // user XAMPP
$password = "";      // ถ้ามีรหัสผ่านให้ใส่
$dbname = "info_games";

// เชื่อมต่อ
$conn = new mysqli($servername, $username, $password, $dbname);
if ($conn->connect_error) {
    die("Connection failed: " . $conn->connect_error);
}

$sql = "SELECT * FROM games ORDER BY metascore DESC";
$result = $conn->query($sql);
?>
<!DOCTYPE html>
<html lang="th">
<head>
    <meta charset="UTF-8">
    <title>Game List</title>
    <style>
        table { border-collapse: collapse; width: 100%; }
        th, td { border: 1px solid #ddd; padding: 8px; }
        th { background: #f2f2f2; }
    </style>
</head>
<body>
<h2>Game List (จาก Metacritic)</h2>
<table>
    <tr>
        <th>Title</th>
        <th>Release Date</th>
        <th>Metascore</th>
        <th>User Score</th>
        <th>Genre</th>
        <th>URL</th>
    </tr>
    <?php while($row = $result->fetch_assoc()): ?>
    <tr>
        <td><?= htmlspecialchars($row['title']) ?></td>
        <td><?= htmlspecialchars($row['release_date']) ?></td>
        <td><?= htmlspecialchars($row['metascore']) ?></td>
        <td><?= htmlspecialchars($row['user_score']) ?></td>
        <td><?= htmlspecialchars($row['genre']) ?></td>
        <td><a href="<?= htmlspecialchars($row['url']) ?>" target="_blank">Link</a></td>
    </tr>
    <?php endwhile; ?>
</table>
</body>
</html>
<?php $conn->close(); ?>
