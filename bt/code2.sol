// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract Bank {

    mapping(address => uint) private balances;

    // Deposit money
    function deposit() public payable {
        require(msg.value > 0, "Enter valid amount");
        balances[msg.sender] += msg.value;
    }

    // Withdraw money
    function withdraw(uint amount) public {
        require(amount > 0, "Enter valid amount");
        require(balances[msg.sender] >= amount,
                "Insufficient balance");

        balances[msg.sender] -= amount;

        payable(msg.sender).transfer(amount);
    }

    // Show balance
    function showBalance() public view returns (uint) {
        return balances[msg.sender];
    }
}