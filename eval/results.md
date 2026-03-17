# Offline Customer Support Chatbot Evaluation

## Scoring Rubric

- Relevance (1-5): How well the response addresses the customer's question.
- Coherence (1-5): How clear, grammatical, and easy the response is to understand.
- Helpfulness (1-5): How actionable and useful the response is for the customer.

## Query Adaptation Notes

| Query # | Ubuntu-Style Support Issue | Adapted E-commerce Query |
| --- | --- | --- |
| 1 | My wifi driver is not working after the latest update. | My discount code is not working at checkout after your latest sale update. |
| 2 | How do I check the logs for the apache server? | How do I track the shipping status of my recent order? |
| 3 | I forgot my root password and cannot log in. | I forgot my account password and cannot sign in to view my orders. |
| 4 | The package manager says there are broken dependencies. | My cart says there is an error and will not let me complete checkout. |
| 5 | How can I install a printer driver on Ubuntu? | How can I add a new shipping address to my account before I place an order? |
| 6 | My system freezes every time I wake it from sleep. | Your app freezes every time I open my saved wishlist. |
| 7 | The update downloaded, but the install keeps failing. | My payment goes through verification, but the order placement keeps failing. |
| 8 | How do I remove an old kernel safely? | How do I cancel an old order that has not shipped yet? |
| 9 | I plugged in my webcam but it is not detected. | I received a gift card, but it is not being detected when I enter the code. |
| 10 | The screen resolution changed and now everything looks wrong. | The product photos on your site look distorted and I cannot tell which color I am ordering. |
| 11 | How do I mount an external drive? | How do I save items for later instead of buying them right now? |
| 12 | I need help connecting to a shared network printer. | I need help sending part of my order to a different address as a gift. |
| 13 | Audio works on speakers but not on my headset. | I can receive order emails, but I am not getting shipping updates by text message. |
| 14 | The application crashes as soon as I open it. | The checkout page closes as soon as I try to apply store credit. |
| 15 | How do I roll back to the previous version after an update? | How do I switch back to the previous size or color after I already updated my order? |
| 16 | The terminal says permission denied when I run the script. | The site says payment denied when I try to use my card, but my bank says the card is fine. |
| 17 | Where can I find the system settings for language and region? | Where can I update the language and region settings for my shopping account? |
| 18 | The backup completed, but I cannot restore the files. | My return was marked received, but I still cannot see my refund in the account. |
| 19 | My Bluetooth mouse disconnects every few minutes. | My subscription box order disappears from my account every few minutes when I refresh the page. |
| 20 | How do I see which processes are using the most memory? | How do I see which items in my cart are causing the total price to increase the most? |

## Results Log

| Query # | Customer Query | Prompting Method | Response | Relevance (1-5) | Coherence (1-5) | Helpfulness (1-5) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | My discount code is not working at checkout after your latest sale update. | Zero-Shot | I'm so sorry to hear that your discount code isn't working as expected. Can you please provide me with the discount code and details of the products in your cart? That way, I can check on the status of your code and assist you further. Additionally, could you also let me know which sale update specifically caused this issue, if any? | TBD | TBD | TBD |
| 1 | My discount code is not working at checkout after your latest sale update. | One-Shot | "I apologize for the inconvenience. Can you please provide me with the exact code you're trying to use and I'll check if it's still valid or if there's an issue with its compatibility? Additionally, I can also look into our latest sale updates to see if there were any changes that might affect your code." | TBD | TBD | TBD |
| 2 | How do I track the shipping status of my recent order? | Zero-Shot | You can check the tracking status of your recent order by logging into your account on our website and clicking on the 'Order History' section. There, you'll be able to view the tracking information provided by our shipping carrier. If you're having trouble locating this information or need further assistance, feel free to reply with any questions and I'll do my best to help! | TBD | TBD | TBD |
| 2 | How do I track the shipping status of my recent order? | One-Shot | "Tracking information for your order can be found by logging into your account on our website, going to 'Order History', and selecting the order with the tracking details. You will also receive an email with a tracking link as soon as your order ships." | TBD | TBD | TBD |
