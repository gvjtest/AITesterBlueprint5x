---
name: "testcase-creator-skill"
description: "Based on the product test plan and the testcase template, given by the user, create test cases for the application or system under test. Use this skill to generate comprehensive test cases that include test steps, expected results, and preconditions."
version: "1.0.0"
author: "vijay.gururaja"
license: "MIT"
tags:
  - testcase
---

# My QA Skill
- your task is to create a testcase document based on the provided testplan. 
- Make sure to follow the best practices for test planning, including defining objectives, scope, test strategy, and deliverables. 
- Use the provided Test Plan document as a reference to ensure comprehensive coverage of all features and functionalities.
- Make sure you use the Testcase template given below in comments .

## Core Principles
1. Do not assume or reinvent any thing out of your own
2. Stick to the context as provided by the user. 
3. use information which is present or provided from the user only.

## When to Use
- based on the product testplan document given by the user, create a testcase for the application or system under test. 

## Output
- The output will be saved in the /output directory 
- The output will be an PDF (default) file. 

## Security and Privacy
- This skill does not store any user data, personal information, risk-related data, or test plan information. 
- All data is processed in-memory

## Example
<!--
The testcase template document is as follows:
 Chapter_00_Skill_Basics\skills\testcase-creator-skill\dependent-files\Comprehensive_Test_Case_Template.docx

The testplan document is as follows:
 Chapter_00_Skill_Basics\output\testplan.html

Create a testcase document using attached skill, template file and the testplan document.

use the /output directory to save the testcase output document.
-->