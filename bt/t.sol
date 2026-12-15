For this practical, yes, you need to write Solidity code because the question explicitly asks you to create and deploy a smart contract.

You need to demonstrate three constructs — Structures, Arrays, and Fallback — then deploy the contract and observe the gas used and transaction fee in Remix IDE.
Solidity program: Student Data Smart Contract



 // SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract StudentData {

    // Structure
    struct Student {
        uint rollNo;
        string name;
        uint age;
    }

    // Array of students
    Student[] public students;

    // Add student
    function addStudent(
        uint _rollNo,
        string memory _name,
        uint _age
    ) public {
        students.push(Student(_rollNo, _name, _age));
    }

    // Get student details
    function getStudent(uint index)
        public
        view
        returns (uint, string memory, uint)
    {
        Student memory s = students[index];
        return (s.rollNo, s.name, s.age);
    }

    // Get total number of students
    function getStudentCount() public view returns (uint) {
        return students.length;
    }

    // Fallback function
    fallback() external payable {
    }
}



Steps to execute in Remix IDE
1. Open Remix IDE.
2. Create a file named StudentData.sol and paste the code.
3. Open Solidity Compiler, select a compatible compiler version (0.8.20 or later), and compile.
4. Open Deploy & Run Transactions.
5. Select Remix VM for practice, or connect MetaMask to an Ethereum test network such as Sepolia.
6. Click Deploy and confirm the transaction if prompted.
7. Under the deployed contract, call addStudent with values such as 1, Chinmay, 20.
8. Call getStudent(0) to view the student details and getStudentCount() to view the number of students.
