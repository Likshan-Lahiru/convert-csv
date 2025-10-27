DROP TABLE IF EXISTS `gv_sales`;
CREATE TABLE `gv_sales` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `date` DATE NULL,
  `submitted_date` DATE NULL,
  `call_id` VARCHAR(26) NULL,
  `tax_id` VARCHAR(26) NULL,
  `rep_type` VARCHAR(19) NULL,
  `payment_mode` VARCHAR(16) NULL,
  `order_type` VARCHAR(22) NULL,
  `serial_number` VARCHAR(19) NULL,
  `asm` VARCHAR(30) NULL,
  `distributor_id` VARCHAR(22) NULL,
  `distributor` VARCHAR(58) NULL,
  `sales_rep_id` VARCHAR(20) NULL,
  `sales_representive` VARCHAR(61) NULL,
  `type_txn` VARCHAR(16) NULL,
  `line_type` VARCHAR(23) NULL,
  `type` VARCHAR(35) NULL,
  `invoice_type` VARCHAR(24) NULL,
  `route` VARCHAR(60) NULL,
  `sales_model` VARCHAR(17) NULL,
  `customer_id` VARCHAR(20) NULL,
  `customer` VARCHAR(53) NULL,
  `customer_status` VARCHAR(16) NULL,
  `normal_direct` VARCHAR(16) NULL,
  `outlet_type` VARCHAR(17) NULL,
  `outlet_group` VARCHAR(35) NULL,
  `outlet_class` VARCHAR(17) NULL,
  `agency` VARCHAR(16) NULL,
  `brand` VARCHAR(24) NULL,
  `category` VARCHAR(47) NULL,
  `product_id` VARCHAR(23) NULL,
  `product` VARCHAR(56) NULL,
  `product_group` VARCHAR(30) NULL,
  `sales_org` VARCHAR(17) NULL,
  `total_unit` INT NULL,
  `total_free_unit` INT NULL,
  `qty_conv` INT NULL,
  `sales_in_tonnage` INT NULL,
  `free_in_tonnage` INT NULL,
  `unit_price` DECIMAL(8,2) NULL,
  `gross_value` DECIMAL(12,2) NULL,
  `line_discount` DECIMAL(11,2) NULL,
  `doc_discount` INT NULL,
  `group_discount` INT NULL,
  `addi_line_disc` INT NULL,
  `addi_group_disc` INT NULL,
  `company_discount` INT NULL,
  `total_discount` DECIMAL(11,2) NULL,
  `net_value` DECIMAL(12,2) NULL,
  `return_reason` VARCHAR(25) NULL,
  `customer_ref` VARCHAR(26) NULL,
  `town` VARCHAR(27) NULL,
  `area` VARCHAR(22) NULL,
  `region` VARCHAR(31) NULL,
  `territory` VARCHAR(25) NULL,
  `category1` VARCHAR(24) NULL,
  `category2` VARCHAR(47) NULL,
  `category3` VARCHAR(22) NULL,
  `category4` VARCHAR(31) NULL,
  `category5` VARCHAR(50) NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Bulk import (fast). Ensure LOCAL INFILE is enabled:
--   Server (once): SET GLOBAL local_infile=1;
--   Client usage:  mysql --local-infile=1 -u user -p
LOAD DATA LOCAL INFILE '/mnt/data/gvSales.csv'
INTO TABLE `gv_sales`
CHARACTER SET utf8mb4
FIELDS TERMINATED BY ',' ENCLOSED BY '"' ESCAPED BY '\\'
LINES TERMINATED BY '\n'
IGNORE 1 LINES
(`date`, `submitted_date`, `call_id`, `tax_id`, `rep_type`, `payment_mode`, `order_type`, `serial_number`, `asm`, `distributor_id`, `distributor`, `sales_rep_id`, `sales_representive`, `type_txn`, `line_type`, `type`, `invoice_type`, `route`, `sales_model`, `customer_id`, `customer`, `customer_status`, `normal_direct`, `outlet_type`, `outlet_group`, `outlet_class`, `agency`, `brand`, `category`, `product_id`, `product`, `product_group`, `sales_org`, `total_unit`, `total_free_unit`, `qty_conv`, `sales_in_tonnage`, `free_in_tonnage`, `unit_price`, `gross_value`, `line_discount`, `doc_discount`, `group_discount`, `addi_line_disc`, `addi_group_disc`, `company_discount`, `total_discount`, `net_value`, `return_reason`, `customer_ref`, `town`, `area`, `region`, `territory`, `category1`, `category2`, `category3`, `category4`, `category5`);

-- Sample INSERTs
INSERT INTO `gv_sales` (`date`, `submitted_date`, `call_id`, `tax_id`, `rep_type`, `payment_mode`, `order_type`, `serial_number`, `asm`, `distributor_id`, `distributor`, `sales_rep_id`, `sales_representive`, `type_txn`, `line_type`, `type`, `invoice_type`, `route`, `sales_model`, `customer_id`, `customer`, `customer_status`, `normal_direct`, `outlet_type`, `outlet_group`, `outlet_class`, `agency`, `brand`, `category`, `product_id`, `product`, `product_group`, `sales_org`, `total_unit`, `total_free_unit`, `qty_conv`, `sales_in_tonnage`, `free_in_tonnage`, `unit_price`, `gross_value`, `line_discount`, `doc_discount`, `group_discount`, `addi_line_disc`, `addi_group_disc`, `company_discount`, `total_discount`, `net_value`, `return_reason`, `customer_ref`, `town`, `area`, `region`, `territory`, `category1`, `category2`, `category3`, `category4`, `category5`) VALUES ('2025-08-01', '2025-08-01', 'CCAL002660002106', 'CINV002660000652', 'Sales Rep', 'Credit', 'Normal Order', NULL, 'DINIDU SULOCHANA', 'CLLS00262', 'SARATH ELECTRICALS -DISTRIBUTOR', 'NMII001795', 'SUPUN GUNASEKARA - SUPUN GUNASEKARA', 'Sales', 'Free Sales', '07 Days (Credit)', 'Normal Invoice', 'MEEGODA TO MEEPE', 'Van', 'COLO014411', 'A.G.P PICTURE PALACE', 'Active', 'Normal', 'Default', 'ELECTRICALS', 'CLASS C', NULL, 'LED-DOMESTIC', 'ECO SMART BULB/CANDLE', 'LEESBECWLE001', 'ECO BULB-3W-CW-B22', 'LD-EC BLUB ECO', 'Default', 0, 7.0, 1.0, '0', 7.0, 500.0, 0.0, 0.0, 0, 0, 0, 0, 0, 0.0, 0.0, NULL, NULL, 'PADUKKA', 'COLOMBO', 'COLOMBO-01', 'KOTTAWA', 'LED-DOMESTIC', 'ECO SMART BULB/CANDLE', 'BULB', 'ECO BULB', 'ECO BULB-3W');
INSERT INTO `gv_sales` (`date`, `submitted_date`, `call_id`, `tax_id`, `rep_type`, `payment_mode`, `order_type`, `serial_number`, `asm`, `distributor_id`, `distributor`, `sales_rep_id`, `sales_representive`, `type_txn`, `line_type`, `type`, `invoice_type`, `route`, `sales_model`, `customer_id`, `customer`, `customer_status`, `normal_direct`, `outlet_type`, `outlet_group`, `outlet_class`, `agency`, `brand`, `category`, `product_id`, `product`, `product_group`, `sales_org`, `total_unit`, `total_free_unit`, `qty_conv`, `sales_in_tonnage`, `free_in_tonnage`, `unit_price`, `gross_value`, `line_discount`, `doc_discount`, `group_discount`, `addi_line_disc`, `addi_group_disc`, `company_discount`, `total_discount`, `net_value`, `return_reason`, `customer_ref`, `town`, `area`, `region`, `territory`, `category1`, `category2`, `category3`, `category4`, `category5`) VALUES ('2025-08-01', '2025-08-01', 'CCAL002660002106', 'CINV002660000652', 'Sales Rep', 'Credit', 'Normal Order', NULL, 'DINIDU SULOCHANA', 'CLLS00262', 'SARATH ELECTRICALS -DISTRIBUTOR', 'NMII001795', 'SUPUN GUNASEKARA - SUPUN GUNASEKARA', 'Sales', 'Normal Sales', '07 Days (Credit)', 'Normal Invoice', 'MEEGODA TO MEEPE', 'Van', 'COLO014411', 'A.G.P PICTURE PALACE', 'Active', 'Normal', 'Default', 'ELECTRICALS', 'CLASS C', NULL, 'LED-DOMESTIC', 'ECO SMART BULB/CANDLE', 'LEESBECWLE001', 'ECO BULB-3W-CW-B22', 'LD-EC BLUB ECO', 'Default', 7, 0.0, 1.0, '7', 0.0, 500.0, 3500.0, 0.0, 0, 0, 0, 0, 0, 0.0, 3500.0, NULL, NULL, 'PADUKKA', 'COLOMBO', 'COLOMBO-01', 'KOTTAWA', 'LED-DOMESTIC', 'ECO SMART BULB/CANDLE', 'BULB', 'ECO BULB', 'ECO BULB-3W');
INSERT INTO `gv_sales` (`date`, `submitted_date`, `call_id`, `tax_id`, `rep_type`, `payment_mode`, `order_type`, `serial_number`, `asm`, `distributor_id`, `distributor`, `sales_rep_id`, `sales_representive`, `type_txn`, `line_type`, `type`, `invoice_type`, `route`, `sales_model`, `customer_id`, `customer`, `customer_status`, `normal_direct`, `outlet_type`, `outlet_group`, `outlet_class`, `agency`, `brand`, `category`, `product_id`, `product`, `product_group`, `sales_org`, `total_unit`, `total_free_unit`, `qty_conv`, `sales_in_tonnage`, `free_in_tonnage`, `unit_price`, `gross_value`, `line_discount`, `doc_discount`, `group_discount`, `addi_line_disc`, `addi_group_disc`, `company_discount`, `total_discount`, `net_value`, `return_reason`, `customer_ref`, `town`, `area`, `region`, `territory`, `category1`, `category2`, `category3`, `category4`, `category5`) VALUES ('2025-08-01', '2025-08-01', 'CCAL002660002106', 'CINV002660000652', 'Sales Rep', 'Credit', 'Normal Order', NULL, 'DINIDU SULOCHANA', 'CLLS00262', 'SARATH ELECTRICALS -DISTRIBUTOR', 'NMII001795', 'SUPUN GUNASEKARA - SUPUN GUNASEKARA', 'Sales', 'Free Sales', '07 Days (Credit)', 'Normal Invoice', 'MEEGODA TO MEEPE', 'Van', 'COLO014411', 'A.G.P PICTURE PALACE', 'Active', 'Normal', 'Default', 'ELECTRICALS', 'CLASS C', NULL, 'LED-DOMESTIC', 'ECO SMART BULB/CANDLE', 'LEESBEWWLE003', 'ECO BULB-3W-CW-E27', 'LD-EC BLUB ECO', 'Default', 0, 3.0, 1.0, '0', 3.0, 500.0, 0.0, 0.0, 0, 0, 0, 0, 0, 0.0, 0.0, NULL, NULL, 'PADUKKA', 'COLOMBO', 'COLOMBO-01', 'KOTTAWA', 'LED-DOMESTIC', 'ECO SMART BULB/CANDLE', 'BULB', 'ECO BULB', 'ECO BULB-3W');
INSERT INTO `gv_sales` (`date`, `submitted_date`, `call_id`, `tax_id`, `rep_type`, `payment_mode`, `order_type`, `serial_number`, `asm`, `distributor_id`, `distributor`, `sales_rep_id`, `sales_representive`, `type_txn`, `line_type`, `type`, `invoice_type`, `route`, `sales_model`, `customer_id`, `customer`, `customer_status`, `normal_direct`, `outlet_type`, `outlet_group`, `outlet_class`, `agency`, `brand`, `category`, `product_id`, `product`, `product_group`, `sales_org`, `total_unit`, `total_free_unit`, `qty_conv`, `sales_in_tonnage`, `free_in_tonnage`, `unit_price`, `gross_value`, `line_discount`, `doc_discount`, `group_discount`, `addi_line_disc`, `addi_group_disc`, `company_discount`, `total_discount`, `net_value`, `return_reason`, `customer_ref`, `town`, `area`, `region`, `territory`, `category1`, `category2`, `category3`, `category4`, `category5`) VALUES ('2025-08-01', '2025-08-01', 'CCAL002660002106', 'CINV002660000652', 'Sales Rep', 'Credit', 'Normal Order', NULL, 'DINIDU SULOCHANA', 'CLLS00262', 'SARATH ELECTRICALS -DISTRIBUTOR', 'NMII001795', 'SUPUN GUNASEKARA - SUPUN GUNASEKARA', 'Sales', 'Normal Sales', '07 Days (Credit)', 'Normal Invoice', 'MEEGODA TO MEEPE', 'Van', 'COLO014411', 'A.G.P PICTURE PALACE', 'Active', 'Normal', 'Default', 'ELECTRICALS', 'CLASS C', NULL, 'LED-DOMESTIC', 'ECO SMART BULB/CANDLE', 'LEESBEWWLE003', 'ECO BULB-3W-CW-E27', 'LD-EC BLUB ECO', 'Default', 3, 0.0, 1.0, '3', 0.0, 500.0, 1500.0, 0.0, 0, 0, 0, 0, 0, 0.0, 1500.0, NULL, NULL, 'PADUKKA', 'COLOMBO', 'COLOMBO-01', 'KOTTAWA', 'LED-DOMESTIC', 'ECO SMART BULB/CANDLE', 'BULB', 'ECO BULB', 'ECO BULB-3W');
INSERT INTO `gv_sales` (`date`, `submitted_date`, `call_id`, `tax_id`, `rep_type`, `payment_mode`, `order_type`, `serial_number`, `asm`, `distributor_id`, `distributor`, `sales_rep_id`, `sales_representive`, `type_txn`, `line_type`, `type`, `invoice_type`, `route`, `sales_model`, `customer_id`, `customer`, `customer_status`, `normal_direct`, `outlet_type`, `outlet_group`, `outlet_class`, `agency`, `brand`, `category`, `product_id`, `product`, `product_group`, `sales_org`, `total_unit`, `total_free_unit`, `qty_conv`, `sales_in_tonnage`, `free_in_tonnage`, `unit_price`, `gross_value`, `line_discount`, `doc_discount`, `group_discount`, `addi_line_disc`, `addi_group_disc`, `company_discount`, `total_discount`, `net_value`, `return_reason`, `customer_ref`, `town`, `area`, `region`, `territory`, `category1`, `category2`, `category3`, `category4`, `category5`) VALUES ('2025-08-01', '2025-08-01', 'CCAL002660002106', 'CINV002660000652', 'Sales Rep', 'Credit', 'Normal Order', NULL, 'DINIDU SULOCHANA', 'CLLS00262', 'SARATH ELECTRICALS -DISTRIBUTOR', 'NMII001795', 'SUPUN GUNASEKARA - SUPUN GUNASEKARA', 'Sales', 'Free Sales', '07 Days (Credit)', 'Normal Invoice', 'MEEGODA TO MEEPE', 'Van', 'COLO014411', 'A.G.P PICTURE PALACE', 'Active', 'Normal', 'Default', 'ELECTRICALS', 'CLASS C', NULL, 'LED-DOMESTIC', 'ECO SMART BULB/CANDLE', 'LEESBECWLE005', 'ECO BULB-5.5W-CW-B22', 'LD-EC BLUB ECO', 'Default', 0, 7.0, 1.0, '0', 7.0, 650.0, 0.0, 0.0, 0, 0, 0, 0, 0, 0.0, 0.0, NULL, NULL, 'PADUKKA', 'COLOMBO', 'COLOMBO-01', 'KOTTAWA', 'LED-DOMESTIC', 'ECO SMART BULB/CANDLE', 'BULB', 'ECO BULB', 'ECO BULB-5.5W');
