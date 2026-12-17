import torch

# x = torch.tensor([[1], [2], [3]])

# a = x.expand(3, 4)
# b = x.repeat(1, 4)

# print(a)
# print(b)

# print("a stride:", a.stride())
# print("b stride:", b.stride())

# print("x bytes:", x.untyped_storage().nbytes())
# print("a bytes:", a.untyped_storage().nbytes())
# print("b bytes:", b.untyped_storage().nbytes())

# a[1][1] = 5
# print(a)
# print(x)

# a=torch.arange(12).reshape(3,4)
# b=torch.arange(8).reshape(4,2)

# print(a)
# print(b)
# print(a*a)
# print(torch.mul(a,a))
# print(a@b)
# print(torch.matmul(a,b))
# print(torch.mm(a,b))
# print(torch.bmm(a,b))

# import torch

# x = torch.tensor(2.0, requires_grad=True)

# y = x * x
# z = 3 * y + 1

# z.backward()

# print("x:", x)
# print("y:", y)
# print("z:", z)
# print("gradient:", x.grad)

x = torch.arange(24, dtype=torch.float32)
x = x.reshape(2, 3, 4)

y = x[1, :, 1:3]
print(x)
print(y)
print(y.shape)