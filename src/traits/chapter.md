# Traits


## `Display` and `Debug`
The `Display` and `Debug` traits are used to convert types to text. 

{{#playground traits.rs editable}}

The `println!()` macro can do a lot more magic as well, such as formatting numbers in hexadecimal, octal or binary. Since this replaces the standard formatting via the `Display` trait you'll need to remove the `to_string` call for the next part. 

To do this you need to add a specifier in the reference to the argument (the `{}` part in the macro call), first you tell it that you're listing specifiers by adding a semicolon to the reference, and then you can tell it to use hexadecimal (`x`), octal (`o`) or binary (`b`).

Try it yourself!

