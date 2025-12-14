-- MySQL dump 10.13  Distrib 8.0.38, for Win64 (x86_64)
--
-- Host: localhost    Database: smart_canteen_db
-- ------------------------------------------------------
-- Server version	8.0.39

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `inventory`
--

DROP TABLE IF EXISTS `inventory`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `inventory` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(100) NOT NULL,
  `category` varchar(50) DEFAULT NULL,
  `quantity` decimal(10,2) NOT NULL,
  `unit` varchar(20) NOT NULL,
  `min_quantity` decimal(10,2) NOT NULL,
  `price` decimal(10,2) NOT NULL,
  `supplier` varchar(100) DEFAULT NULL,
  `last_updated` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=31 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `inventory`
--

LOCK TABLES `inventory` WRITE;
/*!40000 ALTER TABLE `inventory` DISABLE KEYS */;
INSERT INTO `inventory` VALUES (1,'Rice','Grain',200.00,'kg',50.00,2.50,'Nanjing Grain Supply Co.','2025-06-01 12:36:57'),(2,'Eggs','Dairy',300.00,'pcs',100.00,0.30,'Fresh Farm Eggs Ltd.','2025-06-01 12:36:57'),(3,'Chicken Breast','Meat',100.00,'kg',30.00,6.00,'Poultry Express','2025-06-01 12:36:57'),(4,'Tofu','Soy Products',150.00,'kg',40.00,1.80,'Soy Delights','2025-06-01 12:36:57'),(5,'Pork Mince','Meat',80.00,'kg',20.00,5.50,'Meat Central','2025-06-01 12:36:57'),(6,'Beef Slices','Meat',90.00,'kg',25.00,8.00,'Premium Meats Co.','2025-06-01 12:36:57'),(7,'Broccoli','Vegetables',60.00,'kg',15.00,1.20,'Green Market Farms','2025-06-01 12:36:57'),(8,'Tomatoes','Vegetables',70.00,'kg',20.00,1.00,'Local Veggies Mart','2025-06-01 12:36:57'),(9,'Chili Peppers','Spices',40.00,'kg',10.00,2.00,'Spice Traders Ltd.','2025-06-01 12:36:57'),(10,'Soy Sauce','Condiments',50.00,'L',10.00,3.00,'Condiment Corp.','2025-06-01 12:36:57'),(11,'Cooking Oil','Condiments',100.00,'L',20.00,4.50,'Golden Oils Ltd.','2025-06-01 12:36:57'),(12,'Flour','Baking',200.00,'kg',50.00,1.50,'Baking Supplies Co.','2025-06-01 12:36:57'),(13,'Salt','Spices',60.00,'kg',15.00,0.40,'Essential Spices Inc.','2025-06-01 12:36:57'),(14,'Green Onions','Vegetables',50.00,'kg',10.00,0.90,'Herb House','2025-06-01 12:36:57'),(15,'Ginger','Spices',40.00,'kg',10.00,1.20,'Root Essentials','2025-06-01 12:36:57'),(16,'Garlic','Spices',40.00,'kg',10.00,1.10,'Root Essentials','2025-06-01 12:36:57'),(17,'Spring Roll Wrappers','Pastry',100.00,'packs',20.00,2.00,'BakerMart','2025-06-01 12:36:57'),(18,'Scallion Pancake Dough','Pastry',60.00,'kg',15.00,3.50,'Frozen Goods Ltd.','2025-06-01 12:36:57'),(19,'Dumpling Skins','Pastry',100.00,'packs',25.00,2.20,'Dough Delights','2025-06-01 12:36:57'),(20,'Tea Leaves','Beverages',30.00,'kg',5.00,5.00,'Jasmine Supplies Co.','2025-06-01 12:36:57'),(21,'Seaweed','Dry Goods',20.00,'kg',5.00,4.50,'Ocean Flavors Ltd.','2025-06-01 12:36:57'),(22,'Vermicelli Noodles','Noodles',80.00,'kg',20.00,2.80,'Noodle Network','2025-06-01 12:36:57'),(23,'Wheat Noodles','Noodles',100.00,'kg',30.00,2.50,'Noodle Network','2025-06-01 12:36:57'),(24,'Sesame Paste','Condiments',25.00,'kg',5.00,6.50,'Condiment Corp.','2025-06-01 12:36:57'),(25,'Wonton Skins','Pastry',80.00,'packs',15.00,2.30,'Dough Delights','2025-06-01 12:36:57'),(26,'Fish Fillet','Seafood',60.00,'kg',15.00,7.00,'Seafood Supply','2025-06-01 12:36:57'),(27,'Lamb Chunks','Meat',50.00,'kg',10.00,9.50,'Halal Butchers','2025-06-01 12:36:57'),(28,'Cumin Powder','Spices',20.00,'kg',5.00,3.80,'Spice Traders Ltd.','2025-06-01 12:36:57'),(29,'Frying Oil','Condiments',150.00,'L',30.00,4.20,'Golden Oils Ltd.','2025-06-01 12:36:57'),(30,'Plastic Food Trays','Supplies',500.00,'pcs',100.00,0.15,'Campus Catering Supplies','2025-06-01 12:36:57');
/*!40000 ALTER TABLE `inventory` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `menu_items`
--

DROP TABLE IF EXISTS `menu_items`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `menu_items` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(100) NOT NULL,
  `description` text,
  `price` decimal(10,2) NOT NULL,
  `category` varchar(50) DEFAULT NULL,
  `is_available` tinyint(1) DEFAULT '1',
  `image_url` varchar(255) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=31 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `menu_items`
--

LOCK TABLES `menu_items` WRITE;
/*!40000 ALTER TABLE `menu_items` DISABLE KEYS */;
INSERT INTO `menu_items` VALUES (1,'Fried Rice with Egg','Classic fried rice tossed with scrambled egg and vegetables.',6.00,'Rice',1,'https://example.com/images/fried_rice_egg.jpg','2025-06-01 12:24:42'),(2,'Chicken Curry with Rice','Savory chicken curry served with steamed rice.',7.50,'Rice',1,'https://example.com/images/chicken_curry_rice.jpg','2025-06-01 12:24:42'),(3,'Spicy Sichuan Pork Rice','Sichuan-style spicy pork served with rice.',7.00,'Rice',1,'https://example.com/images/sichuan_pork_rice.jpg','2025-06-01 12:24:42'),(4,'Sweet and Sour Chicken with Rice','Tender chicken in sweet and sour sauce over rice.',7.50,'Rice',1,'https://example.com/images/sweet_sour_chicken.jpg','2025-06-01 12:24:42'),(5,'Mapo Tofu with Steamed Rice','Spicy tofu in Sichuan sauce served with rice.',6.50,'Rice',1,'https://example.com/images/mapo_tofu.jpg','2025-06-01 12:24:42'),(6,'Beef and Broccoli with Rice','Beef stir-fried with broccoli in savory sauce.',8.00,'Rice',1,'https://example.com/images/beef_broccoli.jpg','2025-06-01 12:24:42'),(7,'Hunan Spicy Chicken Rice','Bold and spicy Hunan chicken with rice.',7.50,'Rice',1,'https://example.com/images/hunan_chicken.jpg','2025-06-01 12:24:42'),(8,'Kung Pao Chicken with Rice','Stir-fried chicken with peanuts and chilies.',7.50,'Rice',1,'https://example.com/images/kung_pao.jpg','2025-06-01 12:24:42'),(9,'Lanzhou Beef Noodles','Hand-pulled noodles with spiced beef broth.',9.00,'Noodles',1,'https://example.com/images/lanzhou_noodles.jpg','2025-06-01 12:24:42'),(10,'Fried Noodles with Vegetables','Wok-fried noodles with assorted vegetables.',6.50,'Noodles',1,'https://example.com/images/fried_veggie_noodles.jpg','2025-06-01 12:24:42'),(11,'Dan Dan Noodles','Spicy minced pork noodles with sesame paste.',7.00,'Noodles',1,'https://example.com/images/dan_dan.jpg','2025-06-01 12:24:42'),(12,'Hot and Sour Noodles','Tangy and spicy noodle soup.',6.50,'Noodles',1,'https://example.com/images/hot_sour_noodles.jpg','2025-06-01 12:24:42'),(13,'Tomato and Egg Noodles','Comforting noodle soup with tomato and egg.',6.00,'Noodles',1,'https://example.com/images/tomato_egg_noodles.jpg','2025-06-01 12:24:42'),(14,'Chicken Chow Mein','Crispy noodles stir-fried with chicken.',7.50,'Noodles',1,'https://example.com/images/chow_mein.jpg','2025-06-01 12:24:42'),(15,'Spicy Cold Noodles','Chilled noodles tossed with spicy sauce.',6.00,'Noodles',1,'https://example.com/images/spicy_cold_noodles.jpg','2025-06-01 12:24:42'),(16,'Pork Dumplings (Jiaozi)','Steamed pork dumplings with dipping sauce.',5.00,'Snacks',1,'https://example.com/images/jiaozi.jpg','2025-06-01 12:24:42'),(17,'Pan-fried Baozi','Golden pan-fried stuffed buns.',4.50,'Snacks',1,'https://example.com/images/baozi.jpg','2025-06-01 12:24:42'),(18,'Spring Rolls','Crispy rolls filled with vegetables.',4.00,'Snacks',1,'https://example.com/images/spring_rolls.jpg','2025-06-01 12:24:42'),(19,'Scallion Pancakes','Flaky pancakes with green onions.',4.50,'Snacks',1,'https://example.com/images/scallion_pancakes.jpg','2025-06-01 12:24:42'),(20,'Tea Eggs','Eggs marinated in spiced tea.',2.00,'Snacks',1,'https://example.com/images/tea_eggs.jpg','2025-06-01 12:24:42'),(21,'Spicy Tofu Skewers','Grilled skewers of tofu in spicy rub.',3.50,'Snacks',1,'https://example.com/images/tofu_skewers.jpg','2025-06-01 12:24:42'),(22,'Chicken Wings with Cumin','Fried wings seasoned with cumin and chili.',6.50,'Snacks',1,'https://example.com/images/cumin_wings.jpg','2025-06-01 12:24:42'),(23,'Wonton Soup','Delicate pork wontons in light broth.',5.50,'Soup',1,'https://example.com/images/wonton_soup.jpg','2025-06-01 12:24:42'),(24,'Seaweed and Egg Soup','Warm broth with seaweed and egg drops.',4.00,'Soup',1,'https://example.com/images/seaweed_soup.jpg','2025-06-01 12:24:42'),(25,'Tomato Tofu Soup','Light soup with tofu and tomato.',4.50,'Soup',1,'https://example.com/images/tomato_tofu_soup.jpg','2025-06-01 12:24:42'),(26,'Hot Pot Base Bowl (Mini Version)','DIY mini hot pot with vegetables and protein.',9.50,'Soup',1,'https://example.com/images/mini_hotpot.jpg','2025-06-01 12:24:42'),(27,'Grilled Lamb Skewers','Charcoal-grilled lamb on skewers.',7.00,'Grill',1,'https://example.com/images/lamb_skewers.jpg','2025-06-01 12:24:42'),(28,'Spicy Chicken Kebabs','Juicy chicken skewers with chili rub.',6.50,'Grill',1,'https://example.com/images/chicken_kebabs.jpg','2025-06-01 12:24:42'),(29,'Grilled Fish Fillet with Chili','Tender grilled fish with dry chili.',8.50,'Grill',1,'https://example.com/images/fish_fillet_chili.jpg','2025-06-01 12:24:42'),(30,'Fried Chicken Cutlet (Taiwanese Style)','Crispy large fried chicken breast.',6.50,'Grill',1,'https://example.com/images/fried_cutlet.jpg','2025-06-01 12:24:42');
/*!40000 ALTER TABLE `menu_items` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `notifications`
--

DROP TABLE IF EXISTS `notifications`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `notifications` (
  `id` int NOT NULL AUTO_INCREMENT,
  `type` enum('Info','Warning','Alert','Stock') NOT NULL,
  `recipient_id` int DEFAULT NULL,
  `message` text NOT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `is_read` tinyint(1) DEFAULT '0',
  PRIMARY KEY (`id`),
  KEY `recipient_id` (`recipient_id`),
  CONSTRAINT `notifications_ibfk_1` FOREIGN KEY (`recipient_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `notifications`
--

LOCK TABLES `notifications` WRITE;
/*!40000 ALTER TABLE `notifications` DISABLE KEYS */;
/*!40000 ALTER TABLE `notifications` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `order_items`
--

DROP TABLE IF EXISTS `order_items`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `order_items` (
  `id` int NOT NULL AUTO_INCREMENT,
  `order_id` int NOT NULL,
  `menu_item_id` int NOT NULL,
  `quantity` int NOT NULL,
  `unit_price` decimal(10,2) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `order_id` (`order_id`),
  KEY `menu_item_id` (`menu_item_id`),
  CONSTRAINT `order_items_ibfk_1` FOREIGN KEY (`order_id`) REFERENCES `orders` (`id`),
  CONSTRAINT `order_items_ibfk_2` FOREIGN KEY (`menu_item_id`) REFERENCES `menu_items` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `order_items`
--

LOCK TABLES `order_items` WRITE;
/*!40000 ALTER TABLE `order_items` DISABLE KEYS */;
/*!40000 ALTER TABLE `order_items` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `orders`
--

DROP TABLE IF EXISTS `orders`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `orders` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `table_number` varchar(20) NOT NULL,
  `total_amount` decimal(10,2) NOT NULL,
  `status` enum('pending','preparing','ready','delivered','cancelled') DEFAULT 'pending',
  `order_date` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  CONSTRAINT `orders_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `orders`
--

LOCK TABLES `orders` WRITE;
/*!40000 ALTER TABLE `orders` DISABLE KEYS */;
/*!40000 ALTER TABLE `orders` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `qr_codes`
--

DROP TABLE IF EXISTS `qr_codes`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `qr_codes` (
  `id` int NOT NULL AUTO_INCREMENT,
  `table_number` varchar(20) NOT NULL,
  `qr_code_data` varchar(255) NOT NULL,
  `is_active` tinyint(1) DEFAULT '1',
  `generated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `qr_codes`
--

LOCK TABLES `qr_codes` WRITE;
/*!40000 ALTER TABLE `qr_codes` DISABLE KEYS */;
/*!40000 ALTER TABLE `qr_codes` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `staff`
--

DROP TABLE IF EXISTS `staff`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `staff` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(100) DEFAULT NULL,
  `role` varchar(50) DEFAULT NULL,
  `phone` varchar(20) DEFAULT NULL,
  `email` varchar(100) DEFAULT NULL,
  `gender` varchar(10) DEFAULT NULL,
  `salary` decimal(10,2) DEFAULT NULL,
  `hire_date` date DEFAULT NULL,
  `is_active` tinyint(1) DEFAULT '1',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `staff`
--

LOCK TABLES `staff` WRITE;
/*!40000 ALTER TABLE `staff` DISABLE KEYS */;
INSERT INTO `staff` VALUES (1,'Li Wei','Chef','13811110001','liwei@canteen.cn','Male',6000.00,'2023-03-01',1),(2,'Wang Fang','Cashier','13811110002','wangfang@canteen.cn','Female',4200.00,'2023-05-15',1),(3,'Zhang Ming','Inventory Manager','13811110003','zhangming@canteen.cn','Male',5000.00,'2022-11-01',1),(4,'Chen Li','Chef Assistant','13811110004','chenli@canteen.cn','Female',3800.00,'2023-04-10',1),(5,'Liu Yang','Dishwasher','13811110005','liuyang@canteen.cn','Male',3200.00,'2023-06-20',1),(6,'Sun Mei','Cleaner','13811110006','sunmei@canteen.cn','Female',3100.00,'2023-01-18',1),(7,'Gao Jun','Waiter','13811110007','gaojun@canteen.cn','Male',3500.00,'2024-02-25',1),(8,'Xu Ping','Cook','13811110008','xuping@canteen.cn','Female',5800.00,'2022-09-12',1),(9,'Huang Tao','Cashier','13811110009','huangtao@canteen.cn','Male',4300.00,'2023-07-05',1),(10,'Yang Rui','Procurement Officer','13811110010','yangrui@canteen.cn','Female',5200.00,'2023-08-14',1);
/*!40000 ALTER TABLE `staff` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `staff_sales`
--

DROP TABLE IF EXISTS `staff_sales`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `staff_sales` (
  `id` int NOT NULL AUTO_INCREMENT,
  `staff_id` int NOT NULL,
  `sale_amount` decimal(10,2) NOT NULL,
  `sale_date` date NOT NULL,
  PRIMARY KEY (`id`),
  KEY `staff_id` (`staff_id`),
  CONSTRAINT `staff_sales_ibfk_1` FOREIGN KEY (`staff_id`) REFERENCES `staff` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=56 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `staff_sales`
--

LOCK TABLES `staff_sales` WRITE;
/*!40000 ALTER TABLE `staff_sales` DISABLE KEYS */;
INSERT INTO `staff_sales` VALUES (1,1,150.00,'2023-06-01'),(2,2,200.00,'2023-06-02'),(3,3,250.00,'2023-06-03'),(4,4,100.00,'2023-06-04'),(5,5,80.00,'2023-06-05'),(6,6,90.00,'2023-06-06'),(7,7,120.00,'2023-06-07'),(8,8,140.00,'2023-06-08'),(9,9,180.00,'2023-06-09'),(10,10,200.00,'2023-06-10'),(11,4,432.00,'2025-06-09'),(12,1,134.25,'2025-06-06'),(13,1,67.43,'2025-06-21'),(14,1,119.87,'2025-06-11'),(15,1,172.35,'2025-06-01'),(16,2,155.66,'2025-06-21'),(17,2,162.40,'2025-06-05'),(18,2,84.55,'2025-06-08'),(19,2,97.34,'2025-06-09'),(20,2,170.67,'2025-06-20'),(21,3,133.88,'2025-06-05'),(22,3,44.88,'2025-06-02'),(23,3,81.72,'2025-06-20'),(24,4,103.99,'2025-06-01'),(25,4,148.66,'2025-06-13'),(26,4,60.10,'2025-06-12'),(27,4,137.56,'2025-06-01'),(28,4,107.42,'2025-06-11'),(29,5,44.02,'2025-06-13'),(30,5,121.91,'2025-06-14'),(31,5,186.56,'2025-06-09'),(32,5,75.79,'2025-06-20'),(33,5,66.92,'2025-06-16'),(34,1,134.25,'2025-06-06'),(35,2,67.43,'2025-06-21'),(36,4,119.87,'2025-06-11'),(37,10,172.35,'2025-06-01'),(38,8,155.66,'2025-06-21'),(39,7,162.40,'2025-06-05'),(40,5,84.55,'2025-06-08'),(41,3,97.34,'2025-06-09'),(42,6,170.67,'2025-06-20'),(43,9,133.88,'2025-06-05'),(44,1,44.88,'2025-06-02'),(45,2,81.72,'2025-06-20'),(46,3,103.99,'2025-06-01'),(47,4,148.66,'2025-06-13'),(48,5,60.10,'2025-06-12'),(49,6,137.56,'2025-06-01'),(50,7,107.42,'2025-06-11'),(51,6,44.02,'2025-06-13'),(52,10,121.91,'2025-06-14'),(53,1,186.56,'2025-06-09'),(54,3,75.79,'2025-06-20'),(55,7,66.92,'2025-06-16');
/*!40000 ALTER TABLE `staff_sales` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `users`
--

DROP TABLE IF EXISTS `users`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `users` (
  `id` int NOT NULL AUTO_INCREMENT,
  `username` varchar(50) NOT NULL,
  `password` varchar(255) NOT NULL,
  `full_name` varchar(100) NOT NULL,
  `role` enum('admin','staff','customer') NOT NULL,
  `email` varchar(100) DEFAULT NULL,
  `phone` varchar(20) DEFAULT NULL,
  `is_active` tinyint(1) DEFAULT '1',
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB AUTO_INCREMENT=13 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `users`
--

LOCK TABLES `users` WRITE;
/*!40000 ALTER TABLE `users` DISABLE KEYS */;
INSERT INTO `users` VALUES (1,'yeasinnoorakib','Admin123','Admin User','admin','admin@example.com','1234567890',1,'2025-05-31 15:39:52'),(2,'admin','admin123','Administrator','admin','admin@example.com','1234567890',1,'2025-06-01 11:01:24'),(5,'yeasin','akib1234','Administrator','admin','admin@example.com','1234567890',1,'2025-06-01 11:16:54'),(7,'yeasinnoor','b6f45b9705fa4ab5cb516cb816d347000439f4c3a73d492a822d5d71369bed62','Administrator','admin','admin@example.com','1234567890',1,'2025-06-01 11:36:01'),(11,'yeasinnoorakib2542','jKOHyqgDJrTqAuTjOI+Pdg==$2fa083044624ca827c9a378a5b412d97e79c5cf9281def27b42b1488279db52b','Administrator','admin','admin@example.com','1234567890',1,'2025-06-02 16:47:32'),(12,'akib','ZhZFdZALBU4usEaynfrZjw==$98582dacad200a4bcea368dcdca36dc0c57d00ebe6fd950f12decc8c7fb2677a','Administrator','admin','admin@example.com','1234567890',1,'2025-06-02 17:05:04');
/*!40000 ALTER TABLE `users` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2025-06-10  8:26:10
