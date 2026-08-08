-- MySQL dump 10.13  Distrib 8.0.46, for Win64 (x86_64)
--
-- Host: 127.0.0.1    Database: reconciliation_db
-- ------------------------------------------------------
-- Server version	8.0.46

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
-- Table structure for table `aw_calendar`
--

DROP TABLE IF EXISTS `aw_calendar`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `aw_calendar` (
  `Date` text
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `aw_customers`
--

DROP TABLE IF EXISTS `aw_customers`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `aw_customers` (
  `CustomerKey` bigint DEFAULT NULL,
  `Prefix` text,
  `FirstName` text,
  `LastName` text,
  `BirthDate` text,
  `MaritalStatus` text,
  `Gender` text,
  `EmailAddress` text,
  `AnnualIncome` text,
  `TotalChildren` bigint DEFAULT NULL,
  `EducationLevel` text,
  `Occupation` text,
  `HomeOwner` text
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `aw_product_categories`
--

DROP TABLE IF EXISTS `aw_product_categories`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `aw_product_categories` (
  `ProductCategoryKey` bigint DEFAULT NULL,
  `CategoryName` text
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `aw_product_subcategories`
--

DROP TABLE IF EXISTS `aw_product_subcategories`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `aw_product_subcategories` (
  `ProductSubcategoryKey` bigint DEFAULT NULL,
  `SubcategoryName` text,
  `ProductCategoryKey` bigint DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `aw_products`
--

DROP TABLE IF EXISTS `aw_products`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `aw_products` (
  `ProductKey` bigint DEFAULT NULL,
  `ProductSubcategoryKey` bigint DEFAULT NULL,
  `ProductSKU` text,
  `ProductName` text,
  `ModelName` text,
  `ProductDescription` text,
  `ProductColor` text,
  `ProductSize` text,
  `ProductStyle` text,
  `ProductCost` double DEFAULT NULL,
  `ProductPrice` double DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `aw_returns`
--

DROP TABLE IF EXISTS `aw_returns`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `aw_returns` (
  `ReturnDate` text,
  `TerritoryKey` bigint DEFAULT NULL,
  `ProductKey` bigint DEFAULT NULL,
  `ReturnQuantity` bigint DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `aw_sales_2015`
--

DROP TABLE IF EXISTS `aw_sales_2015`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `aw_sales_2015` (
  `OrderDate` text,
  `StockDate` text,
  `OrderNumber` text,
  `ProductKey` bigint DEFAULT NULL,
  `CustomerKey` bigint DEFAULT NULL,
  `TerritoryKey` bigint DEFAULT NULL,
  `OrderLineItem` bigint DEFAULT NULL,
  `OrderQuantity` bigint DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `aw_sales_2016`
--

DROP TABLE IF EXISTS `aw_sales_2016`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `aw_sales_2016` (
  `OrderDate` text,
  `StockDate` text,
  `OrderNumber` text,
  `ProductKey` bigint DEFAULT NULL,
  `CustomerKey` bigint DEFAULT NULL,
  `TerritoryKey` bigint DEFAULT NULL,
  `OrderLineItem` bigint DEFAULT NULL,
  `OrderQuantity` bigint DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `aw_sales_2017`
--

DROP TABLE IF EXISTS `aw_sales_2017`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `aw_sales_2017` (
  `OrderDate` text,
  `StockDate` text,
  `OrderNumber` text,
  `ProductKey` bigint DEFAULT NULL,
  `CustomerKey` bigint DEFAULT NULL,
  `TerritoryKey` bigint DEFAULT NULL,
  `OrderLineItem` bigint DEFAULT NULL,
  `OrderQuantity` bigint DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `aw_territories`
--

DROP TABLE IF EXISTS `aw_territories`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `aw_territories` (
  `SalesTerritoryKey` bigint DEFAULT NULL,
  `Region` text,
  `Country` text,
  `Continent` text
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `data_quality_issues`
--

DROP TABLE IF EXISTS `data_quality_issues`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `data_quality_issues` (
  `issue_id` int NOT NULL AUTO_INCREMENT,
  `order_id` varchar(100) DEFAULT NULL,
  `issue_type` varchar(50) DEFAULT NULL,
  `source_system` varchar(50) DEFAULT NULL,
  `target_system` varchar(50) DEFAULT NULL,
  `sales_amount` decimal(15,2) DEFAULT NULL,
  `finance_amount` decimal(15,2) DEFAULT NULL,
  `difference` decimal(15,2) DEFAULT NULL,
  `pct_difference` decimal(8,2) DEFAULT NULL,
  `description` text,
  `severity` varchar(20) DEFAULT NULL,
  `confidence_pct` int DEFAULT NULL,
  `phase` varchar(20) DEFAULT 'Phase2',
  `detected_at` datetime DEFAULT CURRENT_TIMESTAMP,
  `ai_explanation` text,
  `suggestion` text,
  `action_code` varchar(30) DEFAULT NULL,
  PRIMARY KEY (`issue_id`)
) ENGINE=InnoDB AUTO_INCREMENT=7855 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `olist_customers`
--

DROP TABLE IF EXISTS `olist_customers`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `olist_customers` (
  `customer_id` text,
  `customer_unique_id` text,
  `customer_zip_code_prefix` bigint DEFAULT NULL,
  `customer_city` text,
  `customer_state` text
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `olist_order_items`
--

DROP TABLE IF EXISTS `olist_order_items`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `olist_order_items` (
  `order_id` text,
  `order_item_id` bigint DEFAULT NULL,
  `product_id` text,
  `seller_id` text,
  `shipping_limit_date` text,
  `price` double DEFAULT NULL,
  `freight_value` double DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `olist_order_payments`
--

DROP TABLE IF EXISTS `olist_order_payments`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `olist_order_payments` (
  `order_id` text,
  `payment_sequential` bigint DEFAULT NULL,
  `payment_type` text,
  `payment_installments` bigint DEFAULT NULL,
  `payment_value` double DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `olist_order_reviews`
--

DROP TABLE IF EXISTS `olist_order_reviews`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `olist_order_reviews` (
  `review_id` text,
  `order_id` text,
  `review_score` bigint DEFAULT NULL,
  `review_comment_title` text,
  `review_comment_message` text,
  `review_creation_date` text,
  `review_answer_timestamp` text
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `olist_orders`
--

DROP TABLE IF EXISTS `olist_orders`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `olist_orders` (
  `order_id` text,
  `customer_id` text,
  `order_status` text,
  `order_purchase_timestamp` text,
  `order_approved_at` text,
  `order_delivered_carrier_date` text,
  `order_delivered_customer_date` text,
  `order_estimated_delivery_date` text
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `olist_products`
--

DROP TABLE IF EXISTS `olist_products`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `olist_products` (
  `product_id` text,
  `product_category_name` text,
  `product_name_lenght` double DEFAULT NULL,
  `product_description_lenght` double DEFAULT NULL,
  `product_photos_qty` double DEFAULT NULL,
  `product_weight_g` double DEFAULT NULL,
  `product_length_cm` double DEFAULT NULL,
  `product_height_cm` double DEFAULT NULL,
  `product_width_cm` double DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `olist_sellers`
--

DROP TABLE IF EXISTS `olist_sellers`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `olist_sellers` (
  `seller_id` text,
  `seller_zip_code_prefix` bigint DEFAULT NULL,
  `seller_city` text,
  `seller_state` text
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `reconciliation_customers`
--

DROP TABLE IF EXISTS `reconciliation_customers`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `reconciliation_customers` (
  `customer_id` text,
  `customer_unique_id` text,
  `customer_city` text,
  `customer_state` text,
  `customer_zip_code_prefix` bigint DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `reconciliation_finance`
--

DROP TABLE IF EXISTS `reconciliation_finance`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `reconciliation_finance` (
  `order_id` text,
  `total_amount` double DEFAULT NULL,
  `payment_count` bigint DEFAULT NULL,
  `payment_methods` text
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `reconciliation_sales`
--

DROP TABLE IF EXISTS `reconciliation_sales`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `reconciliation_sales` (
  `order_id` text,
  `customer_id` text,
  `order_date` text,
  `status` text,
  `total_amount` double DEFAULT NULL,
  `item_count` bigint DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `reconciliation_warehouse`
--

DROP TABLE IF EXISTS `reconciliation_warehouse`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `reconciliation_warehouse` (
  `order_id` text,
  `product_id` text,
  `seller_id` text,
  `units_dispatched` bigint DEFAULT NULL,
  `goods_value` double DEFAULT NULL,
  `delivery_date` text
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Temporary view structure for view `vw_data_freshness`
--

DROP TABLE IF EXISTS `vw_data_freshness`;
/*!50001 DROP VIEW IF EXISTS `vw_data_freshness`*/;
SET @saved_cs_client     = @@character_set_client;
/*!50503 SET character_set_client = utf8mb4 */;
/*!50001 CREATE VIEW `vw_data_freshness` AS SELECT 
 1 AS `dataset`,
 1 AS `last_scanned`,
 1 AS `first_scanned`,
 1 AS `hours_since_last_scan`,
 1 AS `total_issues_found`*/;
SET character_set_client = @saved_cs_client;

--
-- Temporary view structure for view `vw_data_quality_score`
--

DROP TABLE IF EXISTS `vw_data_quality_score`;
/*!50001 DROP VIEW IF EXISTS `vw_data_quality_score`*/;
SET @saved_cs_client     = @@character_set_client;
/*!50503 SET character_set_client = utf8mb4 */;
/*!50001 CREATE VIEW `vw_data_quality_score` AS SELECT 
 1 AS `department`,
 1 AS `total_issues`,
 1 AS `critical_count`,
 1 AS `high_count`,
 1 AS `medium_count`,
 1 AS `low_count`,
 1 AS `quality_score_pct`*/;
SET character_set_client = @saved_cs_client;

--
-- Temporary view structure for view `vw_duplicate_summary`
--

DROP TABLE IF EXISTS `vw_duplicate_summary`;
/*!50001 DROP VIEW IF EXISTS `vw_duplicate_summary`*/;
SET @saved_cs_client     = @@character_set_client;
/*!50503 SET character_set_client = utf8mb4 */;
/*!50001 CREATE VIEW `vw_duplicate_summary` AS SELECT 
 1 AS `order_id`,
 1 AS `duplicate_detail`,
 1 AS `confidence_pct`,
 1 AS `detected_at`,
 1 AS `recommended_action`*/;
SET character_set_client = @saved_cs_client;

--
-- Temporary view structure for view `vw_error_trend`
--

DROP TABLE IF EXISTS `vw_error_trend`;
/*!50001 DROP VIEW IF EXISTS `vw_error_trend`*/;
SET @saved_cs_client     = @@character_set_client;
/*!50503 SET character_set_client = utf8mb4 */;
/*!50001 CREATE VIEW `vw_error_trend` AS SELECT 
 1 AS `month`,
 1 AS `issue_type`,
 1 AS `severity`,
 1 AS `issue_count`*/;
SET character_set_client = @saved_cs_client;

--
-- Temporary view structure for view `vw_executive_summary`
--

DROP TABLE IF EXISTS `vw_executive_summary`;
/*!50001 DROP VIEW IF EXISTS `vw_executive_summary`*/;
SET @saved_cs_client     = @@character_set_client;
/*!50503 SET character_set_client = utf8mb4 */;
/*!50001 CREATE VIEW `vw_executive_summary` AS SELECT 
 1 AS `total_records`,
 1 AS `total_issues`,
 1 AS `missing_records`,
 1 AS `duplicate_records`,
 1 AS `anomalies_detected`,
 1 AS `overall_quality_score`*/;
SET character_set_client = @saved_cs_client;

--
-- Final view structure for view `vw_data_freshness`
--

/*!50001 DROP VIEW IF EXISTS `vw_data_freshness`*/;
/*!50001 SET @saved_cs_client          = @@character_set_client */;
/*!50001 SET @saved_cs_results         = @@character_set_results */;
/*!50001 SET @saved_col_connection     = @@collation_connection */;
/*!50001 SET character_set_client      = utf8mb4 */;
/*!50001 SET character_set_results     = utf8mb4 */;
/*!50001 SET collation_connection      = utf8mb4_0900_ai_ci */;
/*!50001 CREATE ALGORITHM=UNDEFINED */
/*!50013 DEFINER=`root`@`localhost` SQL SECURITY DEFINER */
/*!50001 VIEW `vw_data_freshness` AS select `data_quality_issues`.`source_system` AS `dataset`,max(`data_quality_issues`.`detected_at`) AS `last_scanned`,min(`data_quality_issues`.`detected_at`) AS `first_scanned`,timestampdiff(HOUR,max(`data_quality_issues`.`detected_at`),now()) AS `hours_since_last_scan`,count(0) AS `total_issues_found` from `data_quality_issues` group by `data_quality_issues`.`source_system` */;
/*!50001 SET character_set_client      = @saved_cs_client */;
/*!50001 SET character_set_results     = @saved_cs_results */;
/*!50001 SET collation_connection      = @saved_col_connection */;

--
-- Final view structure for view `vw_data_quality_score`
--

/*!50001 DROP VIEW IF EXISTS `vw_data_quality_score`*/;
/*!50001 SET @saved_cs_client          = @@character_set_client */;
/*!50001 SET @saved_cs_results         = @@character_set_results */;
/*!50001 SET @saved_col_connection     = @@collation_connection */;
/*!50001 SET character_set_client      = utf8mb4 */;
/*!50001 SET character_set_results     = utf8mb4 */;
/*!50001 SET collation_connection      = utf8mb4_0900_ai_ci */;
/*!50001 CREATE ALGORITHM=UNDEFINED */
/*!50013 DEFINER=`root`@`localhost` SQL SECURITY DEFINER */
/*!50001 VIEW `vw_data_quality_score` AS select `data_quality_issues`.`source_system` AS `department`,count(0) AS `total_issues`,sum((case when (`data_quality_issues`.`severity` = 'CRITICAL') then 1 else 0 end)) AS `critical_count`,sum((case when (`data_quality_issues`.`severity` = 'HIGH') then 1 else 0 end)) AS `high_count`,sum((case when (`data_quality_issues`.`severity` = 'MEDIUM') then 1 else 0 end)) AS `medium_count`,sum((case when (`data_quality_issues`.`severity` = 'LOW') then 1 else 0 end)) AS `low_count`,round((100 - ((count(0) * 100.0) / (select count(0) from `reconciliation_sales`))),2) AS `quality_score_pct` from `data_quality_issues` group by `data_quality_issues`.`source_system` */;
/*!50001 SET character_set_client      = @saved_cs_client */;
/*!50001 SET character_set_results     = @saved_cs_results */;
/*!50001 SET collation_connection      = @saved_col_connection */;

--
-- Final view structure for view `vw_duplicate_summary`
--

/*!50001 DROP VIEW IF EXISTS `vw_duplicate_summary`*/;
/*!50001 SET @saved_cs_client          = @@character_set_client */;
/*!50001 SET @saved_cs_results         = @@character_set_results */;
/*!50001 SET @saved_col_connection     = @@collation_connection */;
/*!50001 SET character_set_client      = utf8mb4 */;
/*!50001 SET character_set_results     = utf8mb4 */;
/*!50001 SET collation_connection      = utf8mb4_0900_ai_ci */;
/*!50001 CREATE ALGORITHM=UNDEFINED */
/*!50013 DEFINER=`root`@`localhost` SQL SECURITY DEFINER */
/*!50001 VIEW `vw_duplicate_summary` AS select `data_quality_issues`.`order_id` AS `order_id`,`data_quality_issues`.`description` AS `duplicate_detail`,`data_quality_issues`.`confidence_pct` AS `confidence_pct`,`data_quality_issues`.`detected_at` AS `detected_at`,coalesce(`data_quality_issues`.`suggestion`,'Review manually') AS `recommended_action` from `data_quality_issues` where (`data_quality_issues`.`issue_type` = 'DUPLICATE_CUSTOMER') order by `data_quality_issues`.`confidence_pct` desc */;
/*!50001 SET character_set_client      = @saved_cs_client */;
/*!50001 SET character_set_results     = @saved_cs_results */;
/*!50001 SET collation_connection      = @saved_col_connection */;

--
-- Final view structure for view `vw_error_trend`
--

/*!50001 DROP VIEW IF EXISTS `vw_error_trend`*/;
/*!50001 SET @saved_cs_client          = @@character_set_client */;
/*!50001 SET @saved_cs_results         = @@character_set_results */;
/*!50001 SET @saved_col_connection     = @@collation_connection */;
/*!50001 SET character_set_client      = utf8mb4 */;
/*!50001 SET character_set_results     = utf8mb4 */;
/*!50001 SET collation_connection      = utf8mb4_0900_ai_ci */;
/*!50001 CREATE ALGORITHM=UNDEFINED */
/*!50013 DEFINER=`root`@`localhost` SQL SECURITY DEFINER */
/*!50001 VIEW `vw_error_trend` AS select concat(year(`data_quality_issues`.`detected_at`),'-',convert(lpad(month(`data_quality_issues`.`detected_at`),2,'0') using utf8mb4)) AS `month`,`data_quality_issues`.`issue_type` AS `issue_type`,`data_quality_issues`.`severity` AS `severity`,count(0) AS `issue_count` from `data_quality_issues` group by concat(year(`data_quality_issues`.`detected_at`),'-',convert(lpad(month(`data_quality_issues`.`detected_at`),2,'0') using utf8mb4)),`data_quality_issues`.`issue_type`,`data_quality_issues`.`severity` order by `month` */;
/*!50001 SET character_set_client      = @saved_cs_client */;
/*!50001 SET character_set_results     = @saved_cs_results */;
/*!50001 SET collation_connection      = @saved_col_connection */;

--
-- Final view structure for view `vw_executive_summary`
--

/*!50001 DROP VIEW IF EXISTS `vw_executive_summary`*/;
/*!50001 SET @saved_cs_client          = @@character_set_client */;
/*!50001 SET @saved_cs_results         = @@character_set_results */;
/*!50001 SET @saved_col_connection     = @@collation_connection */;
/*!50001 SET character_set_client      = utf8mb4 */;
/*!50001 SET character_set_results     = utf8mb4 */;
/*!50001 SET collation_connection      = utf8mb4_0900_ai_ci */;
/*!50001 CREATE ALGORITHM=UNDEFINED */
/*!50013 DEFINER=`root`@`localhost` SQL SECURITY DEFINER */
/*!50001 VIEW `vw_executive_summary` AS select (select count(0) from `reconciliation_sales`) AS `total_records`,(select count(0) from `data_quality_issues`) AS `total_issues`,(select count(0) from `data_quality_issues` where (`data_quality_issues`.`issue_type` like 'MISSING%')) AS `missing_records`,(select count(0) from `data_quality_issues` where (`data_quality_issues`.`issue_type` = 'DUPLICATE_CUSTOMER')) AS `duplicate_records`,(select count(0) from `data_quality_issues` where (`data_quality_issues`.`issue_type` = 'ANOMALY')) AS `anomalies_detected`,round((100 - (((select count(0) from `data_quality_issues`) * 100.0) / (select count(0) from `reconciliation_sales`))),2) AS `overall_quality_score` */;
/*!50001 SET character_set_client      = @saved_cs_client */;
/*!50001 SET character_set_results     = @saved_cs_results */;
/*!50001 SET collation_connection      = @saved_col_connection */;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-08-08 13:45:15
