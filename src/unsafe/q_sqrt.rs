fn q_sqrt(float: f32) -> f32 {
    union FloatInt {
        f: f32,
        i: u32,
    }
    unsafe {
        let mut fi = FloatInt { f: float };
        fi.i = 0x5f3759df - (fi.i >> 1);
        fi.f = fi.f * (1.5 - 0.5 * float * fi.f * fi.f);
        fi.f
    }
}

fn main() {
    let base = 4.0;
    let result = q_sqrt(base);
    println!("The fast inverse square root of {} is {}", base, result);
}