# Rust Basics

## Intro
Rust looks a lot like other systems languages, with the biggest difference being that you don't have to explicitly add types to any variable declarations.
(you may know this from TypeScript or modern Java as well)

For example for a simple addition program just writing this is enough:

{{#playground basics.rs editable}}

Like most programming languages we have our classic primitive types: signed and unsigned integers (`i32` and `u32` for example), `bool`eans, `char`acters and floats (`f32`).

Next to this we have references (`&{type}`), which allow you to, well, refer to types and their values.

But like most languages (including English) you probably want to make words out of `char`'s, so we also have `String` and `&str`. The difference between these two will be in [ownership](../ownership/chapter.md)

## Mutability
In Rust, you declare variables with the `let` keyword. However, these are immutible by default. See what happens if you try to change the value of one:

{{#playground mutability.rs editable}}

To be able to change the value of a variable you need to make it mutable by adding `mut` in front of the variable name. Try to fix the program above! By making this explicit syntax, you're forced to think if a variable should really be mutable. 

Additionnaly, you can declare a constant with the `const` keyword. These are always immutable, and need to be computable at compile time, not runtime. Watch out, this is not the same as `const` in Typescript! That one is actually similar to `let` in Rust. And `let` in TS is `let mut` in Rust!

## Shadowing
You can shadow an immutable variable by declaring a new variable with the same name as a previous variable. In effect, the second variable overshadows the first, taking any uses of the variable name to itself until either it itself is shadowed or the scope ends. We can shadow a variable by using the same variable’s name and repeating the use of the `let` keyword as follows:

{{#playground shadowing.rs editable}}

This program first binds x to a value of 5. Then, it creates a new variable x by repeating let x = , taking the original value and adding 1 so that the value of x is 6. Then, within an inner scope created with the curly brackets, the third let statement also shadows x and creates a new variable, multiplying the previous value by 2 to give x a value of 12. When that scope is over, the inner shadowing ends and x returns to being 6. See what happens when you run the program.

Shadowing is different from marking a variable as `mut` because we’ll get a compile-time error if we accidentally try to reassign to this variable without using the `let` keyword. By using `let`, we can perform a few transformations on a value but have the variable be immutable after those transformations have completed.

The other difference between `mut` and shadowing is that because we’re effectively creating a new variable when we use the `let` keyword again, we can change the type of the value but reuse the same name. For example, say our program asks a user to show how many spaces they want between some text by inputting space characters, and then we want to store that input as a number:

```
    let spaces = "   ";
    let spaces = spaces.len();
```

If you instead try to use a `let mut` variable without shadowing in the second line, you'll get a compiler error.

## Enums
Rust enums are closer to an abstract superclass than enums in most imperative/oop languages. Enums are essentially one struct with multiple possible bodies, but you need to be explicit about what variant you're talking about.

To check which enum variant you're using you can use the `match` statement. It's a more powerful switch statement which enforces you to go through all variants of a type, and since `u8` is just a regular type it will force you to go through all 256 numbers if you use it in a match statement.

{{#playground enums.rs editable}}

> [!EXERCISE]
> Add another variant to the enum and implement the do_magic function for it.
>
> First just add the new variant to the enum and then see what error the `match` statement produces.



## `Result` and `Option`
The enums `Result` and `Option` are used for error handling. You should see the `Result` enum as an exception, and the `Option` enum as a nullable value.

`Result` has two variants, `Ok` and `Err`. `Ok` is used for the success value, and `Err` if something goes wrong. In the following code we want to make sure that the parameter to foo is a positive number, so we either return the parameter, or an error saying that the parameter isn't positive.

{{#playground result_option.rs editable}}

`Option` has two variants as well, it's either `Some` or `None`. `Some` in this case means it isn't null, and `None` means it is.

> [!EXERCISE]
> Replace the `Result` with and `Option` instead and return "null" when it's a negative number. Rust has good error messages to help you along.
