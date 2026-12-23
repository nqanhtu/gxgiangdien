/** Đúng khi mọi chuỗi đều đã có nội dung thật, không còn chỗ [CHƯA CÓ] */
export const filled = (...texts: string[]) => texts.every((t) => t !== '' && !/\[\p{Lu}{2}[^\]]*\]/u.test(t));
