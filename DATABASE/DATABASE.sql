/*
SQLyog Enterprise - MySQL GUI v6.56
MySQL - 5.5.27 : Database - federated_learning
*********************************************************************
*/

/*!40101 SET NAMES utf8 */;

/*!40101 SET SQL_MODE=''*/;

/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;

CREATE DATABASE /*!32312 IF NOT EXISTS*/`federated_learning` /*!40100 DEFAULT CHARACTER SET utf8 */;

USE `federated_learning`;

/*Table structure for table `hospital_data` */

DROP TABLE IF EXISTS `hospital_data`;

CREATE TABLE `hospital_data` (
  `hospital_name` varchar(1000) DEFAULT NULL,
  `gender` varchar(1000) DEFAULT NULL,
  `age` varchar(1000) DEFAULT NULL,
  `diabetes` varchar(1000) DEFAULT NULL,
  `hypertensive` varchar(1000) DEFAULT NULL,
  `Symptoms` varchar(1000) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8;

/*Data for the table `hospital_data` */

insert  into `hospital_data`(`hospital_name`,`gender`,`age`,`diabetes`,`hypertensive`,`Symptoms`) values ('streamway','0','24','0','0','1'),('streamway','1','25','1','0','2'),('streamway','0','23','1','0','0'),('Gandhi','0','25','1','0','0'),('Gandhi','0','45','0','0','0'),('Gandhi','0','43','0','0','0'),('Gandhi','0','26','0','0','1'),('Gandhi','0','67','0','0','1'),('streamway','0','37','0','1','3');

/*Table structure for table `hsp` */

DROP TABLE IF EXISTS `hsp`;

CREATE TABLE `hsp` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(1000) DEFAULT NULL,
  `mobile` varchar(1000) DEFAULT NULL,
  `location` varchar(1000) DEFAULT NULL,
  `username` varchar(1000) DEFAULT NULL,
  `password` varchar(1000) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8;

/*Data for the table `hsp` */

insert  into `hsp`(`id`,`name`,`mobile`,`location`,`username`,`password`) values (2,'streamway','09493040484','hyderabad','streamway','123'),(3,'Gandhi','1234567890','Sec','gandhi','123');

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
