import { 
  Box, Heading, Text, Button, VStack, HStack, Spacer, Divider, CloseButton, Center 
} from '@chakra-ui/react';
import { useState } from 'react';

export const Cart = ({ cart, onRemove, onEditInfo }: any) => {
  const [isCheckoutComplete, setIsCheckoutComplete] = useState(false);

  // Safe calculation in case cart is undefined
  const safeCart = cart || [];
  const cartTotal = safeCart.reduce((total: number, item: any) => total + (item.price * item.patients.length), 0);

  const needsInfoEdit = (item: any) => {
    if (item.patients.length > 1) return true;
    if (item.patients.length === 1 && item.patients[0].name !== 'Self') return true;
    return false;
  };

  const handleCheckout = () => {
    // DEBUG: This alert MUST show up if the button is clickable
    alert("Checkout initiated!"); 
    setIsCheckoutComplete(true);
  };

  return (
    <Box 
      position="sticky" 
      top="120px" 
      zIndex={1000} // Force layer to top
      borderWidth="1px" 
      borderRadius="lg" 
      p={6} 
      shadow="sm" 
      bg="white"
    >
      {isCheckoutComplete ? (
        <Center flexDirection="column" py={10}>
          <Text fontSize="4xl" mb={4}>✅</Text>
          <Heading size="md" mb={2} color="green.500">Checkout Complete</Heading>
          <Text color="gray.600">Thank you for your order!</Text>
          <Button mt={4} onClick={() => setIsCheckoutComplete(false)}>Reset</Button>
        </Center>
      ) : (
        <>
          <Heading size="md" mb={6}>Your Cart ({safeCart.length})</Heading>
          
          {safeCart.length === 0 ? (
            <Text color="gray.500">Your cart is currently empty.</Text>
          ) : (
            <VStack align="stretch" spacing={6}>
              {safeCart.map((item: any) => (
                <VStack key={item.cartId} align="stretch" spacing={3}>
                  <HStack>
                    <Text fontWeight="semibold">{item.name}</Text>
                    <Spacer />
                    <Text fontWeight="bold">₹{item.price * item.patients.length}</Text>
                    <CloseButton size="sm" onClick={() => onRemove(item.cartId)} />
                  </HStack>
                  <Text fontSize="sm" color="gray.500">
                     {item.patients.length} patient(s)
                  </Text>
                </VStack>
              ))}
              <Divider my={4} />
              <HStack>
                <Text fontWeight="bold" fontSize="lg">Total</Text>
                <Spacer />
                <Text fontWeight="bold" fontSize="xl">₹{cartTotal}</Text>
              </HStack>
              
              <Button 
                colorScheme="green" 
                size="lg" 
                mt={4} 
                onClick={handleCheckout}
                // Removed isDisabled temporarily to test clickability
              >
                Checkout
              </Button>
            </VStack>
          )}
        </>
      )}
    </Box>
  );
};