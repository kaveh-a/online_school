-- MySQL dump 10.13  Distrib 8.0.41, for Win64 (x86_64)
--
-- Host: localhost    Database: online_school
-- ------------------------------------------------------
-- Server version	8.0.41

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
-- Table structure for table `courses`
--

DROP TABLE IF EXISTS `courses`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `courses` (
  `course_name` varchar(20) DEFAULT NULL,
  `course_type` varchar(20) DEFAULT NULL,
  `course_time` varchar(20) DEFAULT NULL,
  `course_start` varchar(20) DEFAULT NULL,
  `course_end` varchar(20) DEFAULT NULL,
  `course_price` varchar(20) DEFAULT NULL,
  `course_teacher` varchar(100) DEFAULT NULL,
  `course_students` varchar(500) DEFAULT NULL,
  `course_id` int NOT NULL AUTO_INCREMENT,
  `teacher_id` int DEFAULT NULL,
  `presence` varchar(30) DEFAULT NULL,
  `class_code` int DEFAULT NULL,
  `details` varchar(30) DEFAULT NULL,
  PRIMARY KEY (`course_id`),
  KEY `courses_teacher` (`teacher_id`),
  CONSTRAINT `courses_teacher` FOREIGN KEY (`teacher_id`) REFERENCES `teachers` (`teacher_code`) ON DELETE SET NULL ON UPDATE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `courses`
--

LOCK TABLES `courses` WRITE;
/*!40000 ALTER TABLE `courses` DISABLE KEYS */;
INSERT INTO `courses` VALUES ('python_advance','network','','1311/1/1','1311/1/1','400','kaveh',NULL,1,NULL,'online',111,'oop'),('python','programming','1 / 3','1405/1/1','1406/1/1','10000','kaveh arabi',NULL,2,NULL,'in person',204,NULL),('java','programming','4','1381/1/1','1398/1/1','10000','kaveh arabi',NULL,3,NULL,'online',202,NULL);
/*!40000 ALTER TABLE `courses` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `employees`
--

DROP TABLE IF EXISTS `employees`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `employees` (
  `employee_code` int NOT NULL,
  `employee_name` varchar(20) DEFAULT NULL,
  `employee_family` varchar(20) DEFAULT NULL,
  `employee_mobile_number` varchar(20) DEFAULT NULL,
  `employee_date_birth` varchar(20) DEFAULT NULL,
  `employee_ostan` varchar(20) DEFAULT NULL,
  `employee_shar` varchar(20) DEFAULT NULL,
  `employee_pelak` varchar(20) DEFAULT NULL,
  `employee_vahed` varchar(20) DEFAULT NULL,
  `employee_kooche` varchar(20) DEFAULT NULL,
  `employee_semat` varchar(20) DEFAULT NULL,
  `employee_sabgeh` varchar(20) DEFAULT NULL,
  `employee_password` varchar(20) DEFAULT NULL,
  `employee_code_meli` varchar(20) DEFAULT NULL,
  `employee_salary` varchar(20) DEFAULT NULL,
  PRIMARY KEY (`employee_code`),
  UNIQUE KEY `unic_employee` (`employee_code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `employees`
--

LOCK TABLES `employees` WRITE;
/*!40000 ALTER TABLE `employees` DISABLE KEYS */;
INSERT INTO `employees` VALUES (1,'kaveh','arabi','09019766526','1387/1/1','tehran','eslamcity','1','1','1','admin','2','0901766526','5561112414','0'),(1387,'kaveh','arabi','09119766526','1387/1/1','tehran','eslamcity','6','1','somaieh','teacher','4','1387','',NULL),(46946334,'kaveh','arabi','09019766526','1387/1/1','yazd','esa','4','4','asasda','it','5','09019766526','',NULL);
/*!40000 ALTER TABLE `employees` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `main_admin`
--

DROP TABLE IF EXISTS `main_admin`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `main_admin` (
  `user_name` varchar(20) DEFAULT NULL,
  `admin_password` varchar(20) DEFAULT NULL,
  `admin_code` int NOT NULL,
  PRIMARY KEY (`admin_code`),
  CONSTRAINT `fk_employee` FOREIGN KEY (`admin_code`) REFERENCES `employees` (`employee_code`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `main_admin`
--

LOCK TABLES `main_admin` WRITE;
/*!40000 ALTER TABLE `main_admin` DISABLE KEYS */;
INSERT INTO `main_admin` VALUES ('main_admin','admin',1);
/*!40000 ALTER TABLE `main_admin` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `shopping_cart`
--

DROP TABLE IF EXISTS `shopping_cart`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `shopping_cart` (
  `student_code` int DEFAULT NULL,
  `payment_status` varchar(20) DEFAULT NULL,
  `payment_method` varchar(20) DEFAULT NULL,
  `payment_date` varchar(20) DEFAULT NULL,
  `payment_time` varchar(20) DEFAULT NULL,
  `order_id` int NOT NULL AUTO_INCREMENT,
  `course_id` int DEFAULT NULL,
  PRIMARY KEY (`order_id`),
  KEY `idx_course_id` (`course_id`),
  KEY `idx_student_course` (`student_code`,`course_id`),
  CONSTRAINT `fk_course_id` FOREIGN KEY (`course_id`) REFERENCES `courses` (`course_id`),
  CONSTRAINT `fk_student_code` FOREIGN KEY (`student_code`) REFERENCES `students` (`student_code`)
) ENGINE=InnoDB AUTO_INCREMENT=13 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `shopping_cart`
--

LOCK TABLES `shopping_cart` WRITE;
/*!40000 ALTER TABLE `shopping_cart` DISABLE KEYS */;
INSERT INTO `shopping_cart` VALUES (1,'Paid','Online','1404-05-08','00:22:11',1,2),(1,'Paid','Online','1404-05-08','00:57:17',5,2),(1,'Paid','Online','1404-05-08','01:00:29',6,3),(1,'Paid','Online','1404-05-08','12:05:24',7,2),(1,'Paid','Online','1404-05-09','14:16:29',8,2),(1,'Paid','Online','1404-05-09','14:23:42',9,2),(1,'Paid','Online','1404-05-09','14:25:00',10,2),(1,'Paid','Online','1404-05-13','20:15:27',11,2),(1,'Paid','Online','1404-05-13','20:40:53',12,2);
/*!40000 ALTER TABLE `shopping_cart` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `students`
--

DROP TABLE IF EXISTS `students`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `students` (
  `student_code` int NOT NULL,
  `student_name` varchar(100) DEFAULT NULL,
  `student_family` varchar(100) DEFAULT NULL,
  `student_mobile_number` varchar(15) DEFAULT NULL,
  `student_password` varchar(50) DEFAULT NULL,
  `classes` varchar(1000) DEFAULT NULL,
  `teacher` varchar(1000) DEFAULT NULL,
  `grades` varchar(1000) DEFAULT NULL,
  `presencea` longtext,
  `shopping_cart` longtext,
  `orders` longtext,
  PRIMARY KEY (`student_code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `students`
--

LOCK TABLES `students` WRITE;
/*!40000 ALTER TABLE `students` DISABLE KEYS */;
INSERT INTO `students` VALUES (1,'kaveh','arab','09019766526','1','python',NULL,'|java : 93|python_advance : 80','| session : 1 .... class : python .... type : online .... presence : present|session : 2 .... class : python .... type : online .... presence : present','','  | python : 1405/1/1 , 1406/1/1 : 10000 , kaveh arabi  = Paid | java : 1381/1/1 , 1398/1/1 : 10000 , kaveh arabi  = Paid | python : 1405/1/1 , 1406/1/1 : 10000 , kaveh arabi  = Paid | python : 1405/1/1 , 1406/1/1 : 10000 , kaveh arabi  = Paid | python : 1405/1/1 , 1406/1/1 : 10000 , kaveh arabi  = Paid | python : 1405/1/1 , 1406/1/1 : 10000 , kaveh arabi  = Paid | python : 1405/1/1 , 1406/1/1 : 10000 , kaveh arabi  = Paid | python : 1405/1/1 , 1406/1/1 : 10000 , kaveh arabi  = Paid'),(14546352,'abolfazl','padidar','09019766526','09019766526',NULL,NULL,NULL,NULL,NULL,NULL),(35891955,'kaveh','ariya','09019766526','09019766526',NULL,NULL,NULL,NULL,NULL,NULL),(46745587,'kian','parsaii','1234','1234',NULL,NULL,NULL,NULL,NULL,NULL),(55533710,'abolfazl','nedaii','09941638306','09941638306',NULL,NULL,NULL,NULL,NULL,NULL),(86554614,'kaveh','aria','09019766523','093934879538',NULL,NULL,NULL,NULL,NULL,NULL),(93088388,'','','1234','1234',NULL,NULL,NULL,NULL,NULL,NULL);
/*!40000 ALTER TABLE `students` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `teachers`
--

DROP TABLE IF EXISTS `teachers`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `teachers` (
  `teacher_code` int NOT NULL,
  `teacher_password` varchar(20) DEFAULT NULL,
  `teacher_classes` varchar(200) DEFAULT NULL,
  `teacher_students` varchar(200) DEFAULT NULL,
  UNIQUE KEY `uc_teacher_code` (`teacher_code`),
  CONSTRAINT `fk_teacher_employee` FOREIGN KEY (`teacher_code`) REFERENCES `employees` (`employee_code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `teachers`
--

LOCK TABLES `teachers` WRITE;
/*!40000 ALTER TABLE `teachers` DISABLE KEYS */;
INSERT INTO `teachers` VALUES (1387,'1387',NULL,' ,1 : kaveh arab,1 : kaveh arab,1 : kaveh arab');
/*!40000 ALTER TABLE `teachers` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2025-08-04 20:58:26
